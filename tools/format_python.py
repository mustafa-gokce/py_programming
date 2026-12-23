"""
Lay out a Python file as docs/STYLE-PYTHON.md says: spaces, blank lines and quotes.

Each format function takes the text of a file and gives the new text.
A text is never changed when the program would not be the same afterwards.
"""

import ast
import dataclasses
import io
import itertools
import keyword
import re
import tokenize

OPENING_BRACKETS = ("(", "[", "{")  # each one opens a level
CLOSING_BRACKETS = (")", "]", "}")  # in the order of the opening ones
SEPARATORS = (",", ":", ";", ".", "...")  # signs without a space before them
UNARY_OPERATORS = ("+", "-", "~", "*", "**", "@")  # they also stand before one value
VALUE_KEYWORDS = ("None", "True", "False")  # a bracket behind them belongs to them
LINE_ENDS = ("NEWLINE", "NL")  # the end of a statement and the end of a line inside it

INDENTATION = 4  # spaces for each block
SUITE_NAMES = ("body", "orelse", "finalbody")  # where a statement keeps its blocks

# prefix, quotes and content of a text
TEXT_LITERAL = re.compile(r"([A-Za-z]*)('''|\"\"\"|'|\")(.*)\2", re.DOTALL)

# lines that belong to the block above them
FOLLOWING_LINE = re.compile(r"\s*(else|elif|except|finally)\b")


@dataclasses.dataclass(frozen=True)
class Token:
    """
    One part of a line: a name, a number, a text, an operator, a comment or a line end.
    """

    kind: str  # name of the kind in the module token
    text: str  # the text as it stands in the file
    first_row: int  # row of the first character, from 1
    first_column: int  # column of the first character, from 0
    last_row: int  # row of the last character
    last_column: int  # column behind the last character

    def is_operator(self) -> bool:
        """
        Get whether it is an operator, brackets and separators are none.
        """
        others = OPENING_BRACKETS + CLOSING_BRACKETS + SEPARATORS

        # expose the answer
        return self.kind == "OP" and self.text not in others

    def is_keyword(self) -> bool:
        """
        Get whether it is a keyword that is no value.
        """
        return keyword.iskeyword(self.text) and self.text not in VALUE_KEYWORDS


@dataclasses.dataclass
class Level:
    """
    An open bracket and what is known about its content, the first level is the line.
    """

    bracket: str  # the opening bracket, empty for the line itself
    line_indentation: int = 0  # spaces before the line with the bracket
    content_column: int = 0  # column of the first value behind the bracket
    hanging: bool = False  # the first value stands on the next line
    hinted: bool = False  # a type hint stands before the next =
    lambda_count: int = 0  # open lambdas, their colon has not come yet

    def get_indentation(self, closing: bool) -> int:
        """
        Get the indentation of a line that starts inside this bracket.
        """
        if not self.hanging:
            return self.content_column

        # expose the place, the last bracket stands under its line
        return self.line_indentation + (0 if closing else INDENTATION)

    def is_tight_equal(self) -> bool:
        """
        Get whether = stands without spaces, as in a call.
        """
        return self.lambda_count > 0 or (bool(self.bracket) and not self.hinted)


def is_same_program(old_text: str, new_text: str) -> bool:
    """
    Get whether two texts are the same program for Python.
    """
    try:
        return ast.dump(ast.parse(old_text)) == ast.dump(ast.parse(new_text))
    except SyntaxError:
        return False


def read_tokens(text: str) -> list[Token]:
    """
    Read the tokens of a text, an f-string with its braces is one token.
    """
    lines = text.split("\n")
    tokens: list[Token] = []
    depth = 0
    first_row = 0
    first_column = 0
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
                whole = "\n".join(rows)
                tokens.append(Token("STRING", whole, first_row, first_column, *token.end))
        elif depth == 0:
            tokens.append(Token(kind, token.string, *token.start, *token.end))

    # expose the tokens in the order of the file
    return tokens


def _is_unary(previous: Token | None, token: Token) -> bool:
    """
    Get whether an operator stands before its only value.
    """
    if token.kind != "OP" or token.text not in UNARY_OPERATORS:
        return False

    # nothing stands before the first token
    if previous is None:
        return True

    # a sign after a value calculates with two values
    valued = previous.text in CLOSING_BRACKETS + VALUE_KEYWORDS + ("...",)

    # expose the answer
    return not valued and (previous.kind == "OP" or previous.is_keyword())


def _get_space(
    previous: Token,
    token: Token,
    level: Level,
    unary: bool,
    old_space: int,
) -> int:
    """
    Get the number of spaces between two tokens of one line.
    """
    first = previous.text
    second = token.text
    if token.kind == "COMMENT":
        space = 2
    elif first in OPENING_BRACKETS or second in CLOSING_BRACKETS + (",", ";"):
        space = 0
    elif first == ",":
        space = 1
    elif ":" in (first, second) and level.bracket == "[":
        # the colon of a slice keeps the space that its writer gave it
        space = min(old_space, 1)
    elif ":" in (first, second):
        space = 0 if second == ":" else 1
    elif "." in (first, second):
        # a point belongs to its names, only "from . import" has spaces
        space = 1 if first in ("from", "import") or second == "import" else 0
    elif unary or ("=" in (first, second) and level.is_tight_equal()):
        space = 0
    elif second not in ("(", "[") or previous.is_operator() or previous.is_keyword():
        space = 1
    else:
        # a bracket directly after a name is a call or an index
        space = min(old_space, 1) if first in ("match", "case") else 0

    # expose the number
    return space


class SpaceWriter:
    """
    Writer of a program with new spaces, it gets the tokens one after the other.
    """

    def __init__(self) -> None:
        """
        Create a writer without any line.
        """
        self._lines: list[str] = []  # finished lines
        self._comments: list[str] = []  # wait for the line below them
        self._levels = [Level(bracket="")]  # open brackets, the line itself is the first
        self._line = ""  # the line that grows
        self._depth = 0  # open blocks
        self._comment_row = 0  # row of the last waiting comment
        self._previous = None  # the token before in this line
        self._last_part = None  # the token before in this statement, no comment
        self._unary = False  # the last token was a sign of one value

    def add(self, token: Token, following: Token | None) -> None:
        """
        Add a token, the one behind it says whether a bracket hangs.
        """
        waiting = self._previous is None and not self._line and len(self._levels) == 1
        if token.kind in ("INDENT", "DEDENT"):
            self._depth += 1 if token.kind == "INDENT" else -1
        elif waiting and token.kind in ("COMMENT", "NL"):
            self._keep_comment(token)
        elif token.kind in LINE_ENDS:
            self._end_line(token)
        else:
            self._write_space(token)
            self._write_token(token)
            self._remember(token=token, following=following)

    def get_text(self) -> str:
        """
        Get the whole text, with the comments at its end.
        """
        return "\n".join(self._lines + self._comments).rstrip("\n") + "\n"

    def _keep_comment(self, token: Token) -> None:
        """
        Keep a comment or a blank line until the next line knows its indentation.
        """
        if token.kind == "COMMENT":
            self._comments.append(_format_comment(token.text))
            self._comment_row = token.first_row
        elif token.first_row != self._comment_row:
            self._comments.append("")

    def _end_line(self, token: Token) -> None:
        """
        Close the line that grows.
        """
        self._lines.append(self._line)
        self._line = ""
        self._previous = None
        self._unary = False
        if token.kind == "NEWLINE":
            self._last_part = None

    def _write_space(self, token: Token) -> None:
        """
        Write what stands before a token: an indentation, a line break or spaces.
        """
        previous = self._previous
        if previous is None and not self._line:
            indentation = self._depth * INDENTATION
            if len(self._levels) > 1:
                closing = token.text in CLOSING_BRACKETS
                indentation = self._levels[-1].get_indentation(closing)
            margin = " " * indentation
            self._lines += [margin + text if text else "" for text in self._comments]
            self._comments = []
            self._line = margin
        elif previous is not None and token.first_row > previous.last_row:
            self._lines.append(self._line + " \\")
            self._line = " " * (self._depth + 1) * INDENTATION
        elif previous is not None:
            self._line += " " * _get_space(
                previous=previous,
                token=token,
                level=self._levels[-1],
                unary=self._unary,
                old_space=token.first_column - previous.last_column,
            )

    def _write_token(self, token: Token) -> None:
        """
        Write the token itself, a text can go over several lines.
        """
        commented = token.kind == "COMMENT"
        text = _format_comment(token.text) if commented else token.text
        rows = (self._line + text).split("\n")
        self._lines += rows[:-1]
        self._line = rows[-1]

        # remember the sign and the last part of the statement
        self._unary = _is_unary(previous=self._last_part, token=token)
        self._previous = token
        self._last_part = self._last_part if commented else token

    def _remember(self, token: Token, following: Token | None) -> None:
        """
        Remember what the next token has to know about the brackets.
        """
        level = self._levels[-1]
        if token.text == "lambda":
            level.lambda_count += 1
        elif token.text == ":" and level.lambda_count > 0:
            level.lambda_count -= 1
        elif token.text in (":", ","):
            level.hinted = token.text == ":"
        elif token.text in OPENING_BRACKETS:
            new_level = Level(
                bracket=token.text,
                line_indentation=len(self._line) - len(self._line.lstrip()),
                content_column=len(self._line),
                hanging=following is not None and following.kind in ("NL", "COMMENT"),
            )
            self._levels.append(new_level)
        elif token.text in CLOSING_BRACKETS:
            _ = self._levels.pop()


def format_spaces(text: str) -> str:
    """
    Set the spaces inside the lines and the indentation of every line.
    """
    tokens = [token for token in read_tokens(text) if token.kind != "ENDMARKER"]
    writer = SpaceWriter()
    for token, following in itertools.zip_longest(tokens, tokens[1:]):
        writer.add(token=token, following=following)
    new_text = writer.get_text()

    # expose the text, a change of the program itself is never written
    return new_text if is_same_program(old_text=text, new_text=new_text) else text


def _format_comment(text: str) -> str:
    """
    Set one space after the # of a comment.
    """
    return re.sub(r"^#(?=[^\s#!])", "# ", text.rstrip())


def is_docstring(statement: ast.stmt) -> bool:
    """
    Get whether a statement is only a text.
    """
    value = statement.value if isinstance(statement, ast.Expr) else None

    # expose the answer
    return isinstance(value, ast.Constant) and isinstance(value.value, str)


def _get_blocks(tree: ast.Module) -> list[tuple[ast.AST, list[ast.stmt]]]:
    """
    Get every block of a program: its owner and its statements.
    """
    blocks: list[tuple[ast.AST, list[ast.stmt]]] = []
    for node in ast.walk(tree):
        suites = [getattr(node, name, None) for name in SUITE_NAMES]
        blocks += [(node, suite) for suite in suites if suite and isinstance(suite, list)]

    # expose the blocks, the outer ones stand before the inner ones
    return blocks


def _get_first_row(statement: ast.stmt, lines: list[str]) -> int:
    """
    Get the row where a statement starts, with its decorators and the comments above it.
    """
    decorators = getattr(statement, "decorator_list", [])
    row = min([statement.lineno] + [decorator.lineno for decorator in decorators])
    for above in range(row - 1, 0, -1):
        if lines[above - 1].lstrip().startswith("#"):
            row = above
        elif lines[above - 1]:
            break

    # expose the row
    return row


def _get_blank_count(
    owner: ast.AST,
    previous: ast.stmt,
    statement: ast.stmt,
) -> int | None:
    """
    Get the number of blank lines between two statements, None when it is free.
    """
    outside = isinstance(owner, ast.Module)
    definitions = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)
    imports = (ast.Import, ast.ImportFrom)
    count = None
    if isinstance(previous, definitions) or isinstance(statement, definitions):
        count = 2 if outside else 1
    elif is_docstring(previous):
        count = 1 if outside or isinstance(owner, ast.ClassDef) else 0
    elif outside and isinstance(previous, imports) and not isinstance(statement, imports):
        count = 1

    # expose the number
    return count


def _get_wanted_counts(text: str, lines: list[str]) -> dict[int, int]:
    """
    Get the rows that want a number of blank lines above them, with this number.
    """
    counts = {1: 0}
    for owner, block in _get_blocks(ast.parse(text)):
        if not isinstance(owner, ast.Module):
            counts[_get_first_row(statement=block[0], lines=lines)] = 0
        for previous, statement in itertools.pairwise(block):
            count = _get_blank_count(owner=owner, previous=previous, statement=statement)
            if count is not None:
                counts[_get_first_row(statement=statement, lines=lines)] = count

    # expose the rows
    return counts


def format_blank_lines(text: str) -> str:
    """
    Set the blank lines between the statements, and end every line with LF alone.
    """
    old_text = text.replace("\r\n", "\n")

    # the content of a text stays as it is
    kept_rows: set[int] = set()
    for token in read_tokens(old_text):
        if token.kind == "STRING":
            kept_rows.update(range(token.first_row, token.last_row))
    lines = [
        line if row in kept_rows else line.rstrip()
        for row, line in enumerate(old_text.split("\n"), start=1)
    ]

    # everything without a wanted number has one blank line or none
    wanted_counts = _get_wanted_counts(text=old_text, lines=lines)
    new_lines: list[str] = []
    blank_count = 0
    for row, line in enumerate(lines, start=1):
        outside = row - 1 not in kept_rows
        if not line and outside:
            blank_count += 1
            continue
        following = FOLLOWING_LINE.match(line) is not None and outside
        default_count = 0 if following or not new_lines else min(blank_count, 1)
        new_lines += [""] * wanted_counts.get(row, default_count) + [line]
        blank_count = 0
    new_text = "\n".join(new_lines) + "\n"

    # expose the text, a change of the program itself is never written
    return new_text if is_same_program(old_text=old_text, new_text=new_text) else old_text


def _convert_quotes(literal: str, quote: str) -> str:
    """
    Convert the quotes of a text, one that would need a backslash stays as it is.
    """
    match = TEXT_LITERAL.fullmatch(literal)
    if match is None:
        return literal

    # divide the text into its parts
    prefix, old_quote, content = match.groups()
    new_quote = quote * len(old_quote)

    # the new quotes must not stand in the text
    ended = len(old_quote) > 1 and content.endswith(quote)
    if old_quote == new_quote or new_quote in content or ended:
        return literal

    # remove the backslash of the old quotes, nobody needs it
    if "r" not in prefix.lower() and len(old_quote) == 1:
        content = content.replace("\\" + old_quote, old_quote)

    # expose the text
    return prefix + new_quote + content + new_quote


def format_quotes(text: str) -> str:
    """
    Write every text with double quotes, one inside the braces of an f-string with single.
    """
    lines = text.split("\n")
    offsets = [0] + list(itertools.accumulate(len(line) + 1 for line in lines))

    # the innermost texts are ready before the f-string around them
    depth = 0
    start = 0
    parts: list[tuple[int, int, str]] = []
    inner_parts: list[tuple[int, int, str]] = []
    for token in tokenize.generate_tokens(io.StringIO(text).readline):
        kind = tokenize.tok_name[token.type]
        first_place = offsets[token.start[0] - 1] + token.start[1]
        last_place = offsets[token.end[0] - 1] + token.end[1]
        if kind.endswith("STRING_START"):
            start = first_place if depth == 0 else start
            depth += 1
        elif kind.endswith("STRING_END"):
            depth -= 1
            if depth == 0:
                literal = _replace_parts(text=text[:last_place], parts=inner_parts)
                new_literal = _convert_quotes(literal=literal[start:], quote='"')
                parts.append((start, last_place, new_literal))
                inner_parts = []
        elif kind == "STRING" and depth == 0:
            new_literal = _convert_quotes(literal=token.string, quote='"')
            parts.append((first_place, last_place, new_literal))
        elif kind == "STRING" and depth == 1:
            new_literal = _convert_quotes(literal=token.string, quote="'")
            inner_parts.append((first_place, last_place, new_literal))
    new_text = _replace_parts(text=text, parts=parts)

    # expose the text, a change of the program itself is never written
    return new_text if is_same_program(old_text=text, new_text=new_text) else text


def _replace_parts(text: str, parts: list[tuple[int, int, str]]) -> str:
    """
    Replace parts of a text: the first place, the place behind it and the new content.
    """
    new_text = text
    for first_place, last_place, content in reversed(parts):
        new_text = new_text[:first_place] + content + new_text[last_place:]

    # expose the text
    return new_text
