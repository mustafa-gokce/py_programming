"""
Check the comments: the rules P-5.
"""

import ast
import keyword
import re

import format_python
import style_functions
import style_layout
import style_source
import style_tree

# comments that quiet a tool
QUIET_COMMENT = re.compile(r"noqa|nosec|pylint:|pragma:|type:\s*ignore|fmt:\s*(on|off)")

# a capitalized ordinary word, acronyms and names stay allowed
CAPITALIZED_WORD = re.compile(r"([A-Z][a-z]+)([\s,.;:]|$)")

# words that always have a capital letter, a file may also use the names in its code
PROPER_NAMES = (
    "Python",
    "Windows",
    "Linux",
    "Ubuntu",
    "Unix",
    "Unicode",
    "Enter",
    "Celsius",
    "Fahrenheit",
    "English",
    "Turkish",
    "German",
    "French",
    "Spanish",
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday",
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December",
)

HEADING = re.compile(r"-{3,} .+ -{3,}")  # a line between the parts of a long file
OPEN_WORK = re.compile(r"\b(TODO|FIXME|XXX|HACK)\b|#\d+")  # work for later, an issue
SECOND_SENTENCE = re.compile(r"[a-z)\]\"]\. +\w")  # a full stop inside a comment
HISTORY = re.compile(r"\b(no longer|anymore|before it was)\b|^now\b")  # about old code

# how a comment does not start, a block is an order or says what must be true
WRONG_START = re.compile(r"(check (if|whether)|(now|first|then|here)? ?we)\b")

# the statements that somebody has quieted when a comment is code
OLD_CODE = (ast.Assign, ast.AugAssign, ast.Import, ast.ImportFrom, ast.Delete, ast.Raise)


def check_comment_form(source: style_source.Source) -> style_source.Places:
    """
    Check that a comment is one short line in lower case without a full stop.
    """
    names = _list_known_words(source)
    for row, comment in source.comments.items():
        text = comment.lstrip("#").strip()
        if QUIET_COMMENT.match(text) or HEADING.fullmatch(text):
            continue

        # check the line itself
        word = CAPITALIZED_WORD.match(text.removeprefix("NOTE: "))
        if not text:
            yield row, "empty comment"
        elif re.search(r"[.;:]$", text) and "http" not in text:
            yield row, "comment ends with punctuation"
        elif word is not None and word.group(1) not in names:
            yield row, "comment starts with a capital letter"

        # check the line above it
        if source.is_alone(row) and source.is_alone(row - 1):
            yield row, "comment has more than one line"


def _list_known_words(source: style_source.Source) -> set[str]:
    """
    List the words that may start a comment with a capital letter: Book, "Ada".
    """
    names = set(PROPER_NAMES) | set(keyword.kwlist)
    names |= {name for _, name, _ in style_source.list_new_names(source)}
    for node in source.find(ast.Name, ast.Attribute):
        names.update(style_tree.get_name(node).split("."))

    # expose the names with the texts of the code
    return names | {str(node.value) for node in source.find(ast.Constant)}


def check_comment_place(source: style_source.Source) -> style_source.Places:
    """
    Check that a comment opens a block and stands directly above its code.
    """
    owners = source.find(ast.Module, *style_tree.DEFINITIONS)
    docstrings = [style_tree.get_docstring(owner) for owner in owners]
    free_rows = {node.end_lineno + 1 for node in docstrings if node is not None}
    class_rows = {node.lineno for node in source.find(ast.ClassDef)}
    for row in source.comments:
        if not source.is_alone(row) or row in source.inner_rows:
            continue

        # only the first of two lines counts here
        if source.is_alone(row - 1):
            continue
        above = source.get_line(row - 1)
        opened = not above or re.search(r":\s*(#.*)?$", above)
        if not opened and row not in free_rows:
            yield row, "comment follows code without a blank line"
        if not source.get_line(row + 1) and not source.get_line(row).endswith("---"):
            yield row, "comment is followed by a blank line"
        elif row + 1 in class_rows:
            yield row, "comment above a class, its docstring says what it is"


def check_block_comments(source: style_source.Source) -> style_source.Places:
    """
    Check that every block of statements after a blank line starts with a comment.
    """
    inner_ends = {node.end_lineno + 1 for node in source.find(*style_tree.FUNCTIONS)}
    definitions = style_tree.DEFINITIONS + style_tree.IMPORTS
    for node in source.find(ast.stmt):
        owner = source.parents[node]
        if isinstance(node, definitions) or isinstance(owner, ast.ClassDef):
            continue

        # find the constants of the file
        outside = isinstance(owner, ast.Module)
        constant = style_tree.UPPER_CASE.fullmatch(style_tree.get_target_name(node))

        # leave them out, and the guard and the docstrings
        free = style_tree.is_guard(node) or format_python.is_docstring(node)
        if free or (outside and constant is not None):
            continue

        # the blank line after a function inside a function is no choice of its writer
        blank = node.lineno > 1 and not source.get_line(node.lineno - 1)
        if blank and (outside or node.lineno - 1 not in inner_ends):
            yield node.lineno, "block without a comment"


def check_comment_words(source: style_source.Source) -> style_source.Places:
    """
    Find open work, old code, history and second sentences in the comments.
    """
    for row, comment in source.comments.items():
        text = comment.lstrip("#").strip()
        if QUIET_COMMENT.match(text):
            yield row, "comment that quiets a tool, repair the code"
        elif OPEN_WORK.search(text):
            yield row, "open work belongs to the issues, not to the code"
        elif _is_old_code(text):
            yield row, "code in a comment, remove it"
        elif SECOND_SENTENCE.search(text):
            yield row, "two sentences in one comment"
        elif HISTORY.search(text):
            yield row, "a comment says what is, not what was"


def _is_old_code(text: str) -> bool:
    """
    Get whether a comment is a line of code that somebody has quieted.
    """
    try:
        body = ast.parse(text).body
    except (SyntaxError, ValueError):
        return False

    # a single word is code for Python too, but no call
    words = [part.value for part in body if isinstance(part, ast.Expr)]
    called = any(isinstance(word, ast.Call) for word in words)

    # expose the answer
    return called or any(isinstance(part, OLD_CODE) for part in body)


def check_trailing_comments(source: style_source.Source) -> style_source.Places:
    """
    Find comments behind code that is no constant, no field and no first value.
    """
    allowed_rows: set[int] = set()
    for node in source.find(ast.Assign, ast.AnnAssign):
        field = isinstance(source.parents[node], ast.ClassDef)
        constant = style_tree.UPPER_CASE.fullmatch(style_tree.get_target_name(node))
        if field or constant or _is_first_value(source=source, node=node):
            allowed_rows.update(range(node.lineno, node.end_lineno + 1))
    for row in source.comments:
        if not source.is_alone(row) and row not in allowed_rows:
            yield row, "comment behind the code, write it above"


def _is_first_value(source: style_source.Source, node: ast.stmt) -> bool:
    """
    Get whether a statement gives an attribute its first value, in __init__ or setUp.
    """
    function = source.parents[node]
    if not isinstance(function, style_tree.FUNCTIONS):
        return False

    # later methods only change the value
    first = function.name in ("__init__", "setUp")
    name = style_tree.get_target_name(node)

    # expose the answer
    return first and re.fullmatch(r"self\.\w+", name) is not None


def check_orders(source: style_source.Source) -> style_source.Places:
    """
    Find comments with other words than the fixed ones, and results without an order.
    """
    for row, comment in source.comments.items():
        start = WRONG_START.match(comment.lstrip("#").strip())
        if start is not None and source.is_alone(row):
            yield row, f'say what must be true or give an order, not "{start.group()}"'
    for function in source.find(*style_tree.FUNCTIONS):
        row = _find_result(function)
        if row is None or not source.is_alone(row - 1):
            continue

        # the comment above a result must start with an order
        word = source.comments[row - 1].lstrip("# ").split(" ")[0]
        if word != "expose" and word.capitalize() not in style_functions.VERBS:
            yield row - 1, f'the result starts with an order such as "expose", not {word}'


def _find_result(function: ast.AST) -> int | None:
    """
    Find the row of the result at the end of a function that has more than one statement.
    """
    body = style_tree.list_code(function)
    while len(body) == 1 and isinstance(body[0], ast.With):
        body = body[0].body

    # a single statement needs no block
    last = body[-1] if len(body) > 1 else None
    if not isinstance(last, ast.Return) or last.value is None:
        return None

    # the exit code of main is no result
    if function.name == "main" and style_tree.is_constant(last.value, int):
        return None

    # expose the row
    return last.lineno


def check_results(source: style_source.Source) -> style_source.Places:
    """
    Find results that do not stand in a last block of their own under a comment.
    """
    for function in source.find(*style_tree.FUNCTIONS):
        row = _find_result(function)
        if row is None:
            continue

        # the block may hold the last steps to the result, but no comment is missing
        if not _is_own_block(source=source, function=function, row=row):
            yield row, "the result does not stand in a block of its own with a comment"


def _is_own_block(source: style_source.Source, function: ast.AST, row: int) -> bool:
    """
    Get whether a result stands alone below a blank line and a comment.
    """
    first = style_tree.list_code(function)[0].lineno

    # expose the answer, the first block has no blank line above
    return source.is_alone(row - 1) and row - 1 > first


def check_constant_comments(source: style_source.Source) -> style_source.Places:
    """
    Find constants without a comment, or with one that has room behind the value.
    """
    for node in source.tree.body:
        name = style_tree.get_target_name(node)
        if style_tree.UPPER_CASE.fullmatch(name):
            yield from _check_value_comment(source=source, node=node, name=name)


def _check_value_comment(
    source: style_source.Source,
    node: ast.stmt,
    name: str,
) -> style_source.Places:
    """
    Check the comment of a constant, a field or an attribute.
    """
    if node.lineno in source.comments or node.end_lineno in source.comments:
        return

    # a comment above the value is the second choice
    if not source.is_alone(node.lineno - 1):
        yield node.lineno, f"{name} has no comment that says its unit or what it is for"
        return

    # it must be too long for the line
    length = len(source.get_line(node.lineno)) + len("  ")
    length += len(source.get_line(node.lineno - 1).strip())
    if node.lineno == node.end_lineno and length <= style_layout.LINE_LENGTH:
        yield node.lineno, f"the comment of {name} has room behind the value"


def check_member_comments(source: style_source.Source) -> style_source.Places:
    """
    Find fields and attributes of a class without a comment.
    """
    seen: set[tuple[ast.AST | None, str]] = set()
    for node in source.find(ast.Assign, ast.AnnAssign):
        field = isinstance(source.parents[node], ast.ClassDef)
        if not field and not _is_first_value(source=source, node=node):
            continue

        # a second value in __init__ has the comment of its block
        name = style_tree.get_target_name(node)
        place = (source.get_class(node), name)
        if place not in seen:
            yield from _check_value_comment(source=source, node=node, name=name)
        seen.add(place)
