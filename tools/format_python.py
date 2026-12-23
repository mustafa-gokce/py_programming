"""
Lay out a Python file as docs/STYLE-PYTHON.md says: the spaces, the blank lines and the quotes.

Each format function takes the text of a file and returns the new text.
A text is never changed when the program would not be the same afterwards.
"""

import ast
import dataclasses
import io
import itertools
import keyword
import re
import tokenize

OPENING_BRACKETS = ("(", "[", "{")
CLOSING_BRACKETS = (")", "]", "}")
SEPARATORS = (",", ":", ";", ".", "...")

# operators that also stand before one value: -1, *values, **options
UNARY_OPERATORS = ("+", "-", "~", "*", "**", "@")

# keywords that are a value, a bracket after them belongs to them
VALUE_KEYWORDS = ("None", "True", "False")

INDENTATION = 4

# prefix, quotes and content of a text
TEXT_LITERAL = re.compile(r"([A-Za-z]*)('''|\"\"\"|'|\")(.*)\2", re.DOTALL)

# lines that belong to the block above them
FOLLOWING_LINE = re.compile(r"\s*(else|elif|except|finally)\b")


@dataclasses.dataclass
class Token:
    """
    One part of a line: a name, a number, a text, an operator, a comment or a line end.
    """

    kind: str
    text: str
    first_row: int
    first_column: int
    last_row: int
    last_column: int

    def is_operator(self) -> bool:
        """
        Tell whether it is an operator, brackets and separators are none.
        """
        return self.kind == "OP" and self.text not in OPENING_BRACKETS + CLOSING_BRACKETS + SEPARATORS

    def is_keyword(self) -> bool:
        """
        Tell whether it is a keyword that is no value.
        """
        return keyword.iskeyword(self.text) and self.text not in VALUE_KEYWORDS


@dataclasses.dataclass
class Level:
    """
    An open bracket and what is known about its content, the first level is the line itself.
    """

    bracket: str
    line_indentation: int = 0
    content_column: int = 0
    is_hanging: bool = False
    has_hint: bool = False
    lambda_count: int = 0

    def get_indentation(self, is_closing: bool) -> int:
        """
        Get the indentation of a line that starts inside this bracket.
        """
        if not self.is_hanging:
            return self.content_column
        return self.line_indentation + (0 if is_closing else INDENTATION)

    def is_tight_equal(self) -> bool:
        """
        Tell whether = stands without spaces, as in a call and before a default value without a hint.
        """
        return self.lambda_count > 0 or (self.bracket != "" and not self.has_hint)


def is_same_program(first: str, second: str) -> bool:
    """
    Tell whether two texts are the same program for Python.
    """
    try:
        return ast.dump(ast.parse(first)) == ast.dump(ast.parse(second))
    except SyntaxError:
        return False


def read_tokens(text: str) -> list[Token]:
    """
    Read the tokens of a text, an f-string with its braces is one token.
    """
    lines = text.split("\n")
    tokens: list[Token] = []
    depth = 0
    first_row, first_column = 0, 0
    for token in tokenize.generate_tokens(io.StringIO(text).readline):
        kind = tokenize.tok_name[token.type]
        if kind.endswith("STRING_START"):
            if depth == 0:
                first_row, first_column = token.start
            depth += 1
        elif kind.endswith("STRING_END"):
            depth -= 1
            if depth == 0:
                rows = lines[first_row - 1:token.end[0]]
                rows[-1] = rows[-1][:token.end[1]]
                rows[0] = rows[0][first_column:]
                tokens.append(Token("STRING", "\n".join(rows), first_row, first_column, *token.end))
        elif depth == 0:
            tokens.append(Token(kind, token.string, *token.start, *token.end))
    return tokens


def is_unary(previous: Token | None, token: Token) -> bool:
    """
    Tell whether an operator stands before its only value.
    """
    if token.kind != "OP" or token.text not in UNARY_OPERATORS:
        return False
    if previous is None:
        return True
    is_after_value = previous.text in CLOSING_BRACKETS + VALUE_KEYWORDS + ("...",)
    return not is_after_value and (previous.kind == "OP" or previous.is_keyword())


def get_space(previous: Token, token: Token, level: Level, is_after_unary: bool, old_space: int) -> int:
    """
    Get the number of spaces between two tokens of one line.
    """
    first, second = previous.text, token.text
    if token.kind == "COMMENT":
        return 2
    if first in OPENING_BRACKETS or second in CLOSING_BRACKETS + (",", ";"):
        return 0
    if first == ",":
        return 1

    # the colon of a slice has the space that its writer gave it
    if ":" in (first, second):
        if level.bracket == "[":
            return min(old_space, 1)
        return 0 if second == ":" else 1

    # a point belongs to its names, only "from . import" has spaces
    if "." in (first, second):
        return 1 if first in ("from", "import") or second == "import" else 0

    # operators
    if is_after_unary:
        return 0
    if "=" in (first, second) and level.is_tight_equal():
        return 0
    if previous.is_operator() or token.is_operator():
        return 1

    # a bracket directly after a name is a call or an index
    if second in ("(", "[") and not previous.is_keyword():
        return min(old_space, 1) if first in ("match", "case") else 0
    return 1


def format_spaces(text: str) -> str:
    """
    Set the spaces inside the lines and the indentation of every line.
    """
    tokens = [token for token in read_tokens(text) if token.kind != "ENDMARKER"]
    lines: list[str] = []
    comments: list[str] = []
    levels = [Level(bracket="")]
    line = ""
    depth = 0
    comment_row = 0
    previous = None
    last_part = None
    is_after_unary = False
    for token, following in itertools.zip_longest(tokens, tokens[1:]):
        # the depth of the blocks
        if token.kind in ("INDENT", "DEDENT"):
            depth += 1 if token.kind == "INDENT" else -1
            continue

        # a comment on a line of its own waits for the line below it, which knows the indentation
        is_first = previous is None and line == ""
        if is_first and len(levels) == 1 and token.kind in ("COMMENT", "NL"):
            if token.kind == "COMMENT":
                comments.append(format_comment(token.text))
                comment_row = token.first_row
            elif token.first_row != comment_row:
                comments.append("")
            continue

        # the end of a line
        if token.kind in ("NEWLINE", "NL"):
            lines.append(line)
            line, previous, is_after_unary = "", None, False
            last_part = None if token.kind == "NEWLINE" else last_part
            continue

        # the start of a line
        if is_first:
            indentation = depth * INDENTATION
            if len(levels) > 1:
                indentation = levels[-1].get_indentation(is_closing=token.text in CLOSING_BRACKETS)
            lines += [" " * indentation + comment if comment else "" for comment in comments]
            comments = []
            line = " " * indentation
        elif previous is not None and token.first_row > previous.last_row:
            lines.append(line + " \\")
            line = " " * (depth + 1) * INDENTATION
        elif previous is not None:
            old_space = token.first_column - previous.last_column
            line += " " * get_space(previous=previous,
                                    token=token,
                                    level=levels[-1],
                                    is_after_unary=is_after_unary,
                                    old_space=old_space)

        # the token itself, a text can go over several lines
        rows = (line + (format_comment(token.text) if token.kind == "COMMENT" else token.text)).split("\n")
        lines += rows[:-1]
        line = rows[-1]
        is_after_unary = is_unary(previous=last_part, token=token)
        previous = token
        last_part = last_part if token.kind == "COMMENT" else token

        # what the next token has to know
        if token.text == "lambda":
            levels[-1].lambda_count += 1
        elif token.text == ":" and levels[-1].lambda_count > 0:
            levels[-1].lambda_count -= 1
        elif token.text in (":", ","):
            levels[-1].has_hint = token.text == ":"
        elif token.text in OPENING_BRACKETS:
            is_hanging = following is not None and following.kind in ("NL", "COMMENT")
            levels.append(Level(bracket=token.text,
                                line_indentation=len(line) - len(line.lstrip()),
                                content_column=len(line),
                                is_hanging=is_hanging))
        elif token.text in CLOSING_BRACKETS:
            levels.pop()
    result = "\n".join(lines + comments).rstrip("\n") + "\n"
    return result if is_same_program(first=text, second=result) else text


def format_comment(text: str) -> str:
    """
    Set one space after the # of a comment.
    """
    return re.sub(r"^#(?=[^\s#!])", "# ", text.rstrip())


def is_docstring(statement: ast.stmt) -> bool:
    """
    Tell whether a statement is only a text.
    """
    return (isinstance(statement, ast.Expr) and isinstance(statement.value, ast.Constant)
            and isinstance(statement.value.value, str))


def get_blocks(tree: ast.Module) -> list[tuple[ast.AST, list[ast.stmt]]]:
    """
    Get every block of a program: its owner and its statements.
    """
    blocks: list[tuple[ast.AST, list[ast.stmt]]] = []
    for node in ast.walk(tree):
        for name in ("body", "orelse", "finalbody"):
            block = getattr(node, name, None)
            if isinstance(block, list) and block:
                blocks.append((node, block))
    return blocks


def get_first_row(statement: ast.stmt, lines: list[str]) -> int:
    """
    Get the row where a statement starts, with its decorators and the comments above it.
    """
    decorators = getattr(statement, "decorator_list", [])
    row = min([statement.lineno] + [decorator.lineno for decorator in decorators])
    for above in range(row - 1, 0, -1):
        if lines[above - 1].lstrip().startswith("#"):
            row = above
        elif lines[above - 1] != "":
            break
    return row


def get_blank_count(owner: ast.AST, previous: ast.stmt, statement: ast.stmt) -> int | None:
    """
    Get the number of blank lines between two statements, None when their writer may choose.
    """
    is_module = isinstance(owner, ast.Module)
    definitions = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)
    if isinstance(previous, definitions) or isinstance(statement, definitions):
        return 2 if is_module else 1
    if is_docstring(previous):
        return 1 if is_module or isinstance(owner, ast.ClassDef) else 0
    imports = (ast.Import, ast.ImportFrom)
    if is_module and isinstance(previous, imports) and not isinstance(statement, imports):
        return 1
    return None


def format_blank_lines(text: str) -> str:
    """
    Set the blank lines between the statements, and end every line with LF and nothing before it.
    """
    lines = text.replace("\r\n", "\n").split("\n")
    text = "\n".join(lines)

    # the content of a text stays as it is
    kept_rows: set[int] = set()
    for token in read_tokens(text):
        if token.kind == "STRING":
            kept_rows.update(range(token.first_row, token.last_row))
    lines = [line if row in kept_rows else line.rstrip() for row, line in enumerate(lines, start=1)]

    # the statements that want a number of blank lines above them
    wanted_counts = {1: 0}
    for owner, block in get_blocks(ast.parse(text)):
        if not isinstance(owner, ast.Module):
            wanted_counts[get_first_row(statement=block[0], lines=lines)] = 0
        for previous, statement in itertools.pairwise(block):
            count = get_blank_count(owner=owner, previous=previous, statement=statement)
            if count is not None:
                wanted_counts[get_first_row(statement=statement, lines=lines)] = count

    # everything else has one blank line or none
    result: list[str] = []
    blank_count = 0
    for row, line in enumerate(lines, start=1):
        if line == "" and row - 1 not in kept_rows:
            blank_count += 1
            continue
        is_following = FOLLOWING_LINE.match(line) is not None and row - 1 not in kept_rows
        default_count = 0 if is_following or not result else min(blank_count, 1)
        result += [""] * wanted_counts.get(row, default_count) + [line]
        blank_count = 0
    new_text = "\n".join(result) + "\n"
    return new_text if is_same_program(first=text, second=new_text) else text


def convert_quotes(literal: str, quote: str) -> str:
    """
    Write a text with other quotes, a text that would need a backslash for them stays as it is.
    """
    match = TEXT_LITERAL.fullmatch(literal)
    if match is None:
        return literal
    prefix, old_quote, content = match.groups()
    new_quote = quote * len(old_quote)
    if old_quote == new_quote or new_quote in content or (len(old_quote) > 1 and content.endswith(quote)):
        return literal
    if "r" not in prefix.lower() and len(old_quote) == 1:
        content = content.replace("\\" + old_quote, old_quote)
    return prefix + new_quote + content + new_quote


def format_quotes(text: str) -> str:
    """
    Write every text with double quotes, and a text inside the braces of an f-string with single quotes.
    """
    lines = text.split("\n")
    offsets = [0] + list(itertools.accumulate(len(line) + 1 for line in lines))

    # the innermost texts are ready before the f-string around them, so the places are kept from the end of the text
    depth = 0
    start = 0
    parts: list[tuple[int, int, str]] = []
    inner_parts: list[tuple[int, int, str]] = []
    for token in tokenize.generate_tokens(io.StringIO(text).readline):
        kind = tokenize.tok_name[token.type]
        first = offsets[token.start[0] - 1] + token.start[1]
        last = offsets[token.end[0] - 1] + token.end[1]
        if kind.endswith("STRING_START"):
            start = first if depth == 0 else start
            depth += 1
        elif kind.endswith("STRING_END"):
            depth -= 1
            if depth == 0:
                literal = replace_parts(text=text[:last], parts=inner_parts)[start:]
                parts.append((start, last, convert_quotes(literal=literal, quote='"')))
                inner_parts = []
        elif kind == "STRING" and depth == 0:
            parts.append((first, last, convert_quotes(literal=token.string, quote='"')))
        elif kind == "STRING" and depth == 1:
            inner_parts.append((first, last, convert_quotes(literal=token.string, quote="'")))
    result = replace_parts(text=text, parts=parts)
    return result if is_same_program(first=text, second=result) else text


def replace_parts(text: str, parts: list[tuple[int, int, str]]) -> str:
    """
    Replace parts of a text, each one is its first place, the place after it and the new content.
    """
    for first, last, content in reversed(parts):
        text = text[:first] + content + text[last:]
    return text
