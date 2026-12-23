"""
Check the layout, the files and the imports: the rules P-1, P-2 and P-3.
"""

import ast
import difflib
import io
import os
import re
import sys
import tokenize

import format_python
import style_source
import style_tree

LINE_LENGTH = 90  # columns, longer lines become too small on the screen

# modules of the standard library that not every system has
SYSTEM_MODULES = (
    "curses",
    "fcntl",
    "grp",
    "msvcrt",
    "nt",
    "posix",
    "pty",
    "pwd",
    "readline",
    "resource",
    "syslog",
    "termios",
    "tkinter",
    "tty",
    "turtle",
    "winreg",
    "winsound",
)

BYTE_ORDER_MARK = "﻿"  # what some editors write in front of a file


def _compare_layout(source: style_source.Source, new_text: str) -> style_source.Places:
    """
    Compare a file with the text that the formatter makes of it.
    """
    old_lines = source.text.split("\n")
    new_lines = new_text.split("\n")
    matcher = difflib.SequenceMatcher(None, old_lines, new_lines, autojunk=False)
    for kind, first, last, new_first, new_last in matcher.get_opcodes():
        new_line = new_lines[new_first].strip() if new_last - new_first == 1 else ""
        if kind == "replace" and new_line and new_line != old_lines[first].strip():
            yield first + 1, f"the formatter writes: {new_line}"
        elif kind != "equal":
            count = max(1, last - first)
            yield first + 1, f"the layout differs from the formatter in {count} lines"


def check_spaces(source: style_source.Source) -> style_source.Places:
    """
    Compare the spaces and the indentation.
    """
    # leave the ends of the lines to the next check
    new_text = format_python.format_spaces(source.text)
    old_text = "\n".join(line.rstrip() for line in source.lines).rstrip("\n") + "\n"
    if new_text != old_text:
        yield from _compare_layout(source=source, new_text=new_text)


def check_blank_lines(source: style_source.Source) -> style_source.Places:
    """
    Compare the blank lines and the line ends.
    """
    if source.text != source.original_text:
        yield 1, "the lines end with CR LF"
    elif source.text.strip():
        new_text = format_python.format_blank_lines(source.text)
        yield from _compare_layout(source=source, new_text=new_text)


def check_quotes(source: style_source.Source) -> style_source.Places:
    """
    Compare the quotes.
    """
    new_text = format_python.format_quotes(source.text)
    yield from _compare_layout(source=source, new_text=new_text)


def check_line_length(source: style_source.Source) -> style_source.Places:
    """
    Find lines that are too long.
    """
    for row, line in enumerate(source.lines, start=1):
        yield from list_long_line(row=row, line=line)


def list_long_line(row: int, line: str) -> list[tuple[int, str]]:
    """
    List the finding of one line, none when it is short enough.
    """
    if len(line) <= LINE_LENGTH:
        return []

    # expose the row with the message
    return [(row, f"the line has {len(line)} columns, {LINE_LENGTH} are allowed")]


def check_one_statement(source: style_source.Source) -> style_source.Places:
    """
    Find lines with more than one statement or variable.
    """
    rows: set[int] = set()
    for node in source.find(ast.stmt):
        if node.lineno in rows:
            yield node.lineno, "two statements on one line"
        rows.add(node.lineno)
    for node in source.find(ast.Assign):
        # first, second = second, first changes places and needs one line
        names = _list_parts(node.targets[0])
        values = _list_parts(node.value)
        paired = bool(names and values)
        if len(node.targets) > 1 or (paired and sorted(names) != sorted(values)):
            yield node.lineno, "two variables on one line"

    # find what the tree does not show
    for row, line in enumerate(source.lines, start=1):
        opened = re.match(r"\s*(else|try|finally|except\b.*):\s*[^#\s]", line)
        if opened and row not in source.inner_rows:
            yield row, "two statements on one line"
        continued = line.endswith("\\") and row + 1 not in source.inner_rows
        if continued and row not in source.comments:
            yield row, "line that goes on after a backslash, use brackets"
    for token in tokenize.generate_tokens(io.StringIO(source.text).readline):
        if token.string == ";" and token.type == tokenize.OP:
            yield token.start[0], "semicolon"


def _list_parts(node: ast.expr) -> list[str]:
    """
    List the parts of a tuple as they are written, nothing for another value.
    """
    parts = node.elts if isinstance(node, ast.Tuple) else []

    # expose their texts
    return [ast.unparse(part) for part in parts]


def check_split_calls(source: style_source.Source) -> style_source.Places:
    """
    Find calls and definitions of several lines without one line for every value.
    """
    openings: list[format_python.Token] = []
    tokens = format_python.read_tokens(source.text)
    for previous, token in zip(tokens, tokens[1:]):
        if previous.kind == "OP" and previous.text in format_python.OPENING_BRACKETS:
            openings.append(token)
        if token.kind == "OP" and token.text in format_python.CLOSING_BRACKETS:
            hanging = openings.pop().kind in ("NL", "COMMENT")
            if hanging and previous.kind != "NL":
                yield token.first_row, "the last bracket has a line of its own here"
    for node in source.find(ast.Call, *style_tree.FUNCTIONS):
        called = isinstance(node, ast.Call)
        values = node.args + node.keywords if called else style_tree.list_parameters(node)
        row_count = len({value.lineno for value in values})
        if row_count > 1 and row_count != len(values):
            yield node.lineno, "the values stand on several lines, but not one on each"


def check_file_name(source: style_source.Source) -> style_source.Places:
    """
    Check the name of the file, of a package the name of its folder.
    """
    name = source.name
    if name == "__init__":
        name = os.path.basename(os.path.dirname(source.path))
    if name in sys.stdlib_module_names:
        yield 1, f"{name} is the name of a module of Python"
    elif name != "__main__" and not re.fullmatch(r"[a-z][a-z0-9_]*", name):
        yield 1, "the file name is not in lower case with _ between the words"


def check_module_docstring(source: style_source.Source) -> style_source.Places:
    """
    Check that a file starts with its docstring, a test file too.
    """
    if source.name != "__init__" and style_tree.get_docstring(source.tree) is None:
        yield 1, "file without a docstring"


def check_top_level(source: style_source.Source) -> style_source.Places:
    """
    Check that a file holds only definitions outside of its functions.
    """
    allowed_kinds = style_tree.DEFINITIONS + style_tree.IMPORTS + (ast.TypeAlias,)
    for statement in source.tree.body:
        if isinstance(statement, allowed_kinds) or style_tree.is_guard(statement):
            continue

        # a docstring may stand there
        if format_python.is_docstring(statement):
            continue

        # only constants and types are left
        names = [style_tree.get_name(node) for node in style_tree.list_targets(statement)]
        if not names:
            yield statement.lineno, "code outside of the functions"
            continue
        constant = all(style_tree.UPPER_CASE.fullmatch(name) for name in names)
        if not constant and not style_tree.is_hint(statement):
            yield statement.lineno, "variable outside of the functions"


def check_guard(source: style_source.Source) -> style_source.Places:
    """
    Check main and the guard at the end of the file.
    """
    body = source.tree.body
    guards = [statement for statement in body if style_tree.is_guard(statement)]
    functions = [node for node in body if isinstance(node, style_tree.FUNCTIONS)]
    mains = [function for function in functions if function.name == "main"]
    if mains and not guards:
        yield mains[0].lineno, 'main without if __name__ == "__main__"'
    for guard in guards:
        calls = [ast.unparse(statement) for statement in guard.body]
        if calls not in (["main()"], ["sys.exit(main())"]) or guard.orelse:
            yield guard.lineno, "the guard does more than main() or sys.exit(main())"
        if guard is not body[-1]:
            yield guard.lineno, "the guard is not the end of the file"
        if mains and functions[-1].name != "main":
            yield mains[0].lineno, "main is not the last function"


def check_first_line(source: style_source.Source) -> style_source.Places:
    """
    Find lines at the start that only a system or an old Python needs.
    """
    if source.text.startswith(BYTE_ORDER_MARK):
        yield 1, "the file starts with a byte order mark"
    for row, line in enumerate(source.lines[:2], start=1):
        if re.match(r"#!|#.*coding[:=]", line):
            yield row, "line for the system or for the encoding"


def check_package_file(source: style_source.Source) -> style_source.Places:
    """
    Check that an __init__.py holds no code.
    """
    if source.name == "__init__":
        for statement in source.tree.body:
            if not format_python.is_docstring(statement):
                yield statement.lineno, "code in __init__.py"


def check_import_form(source: style_source.Source) -> style_source.Places:
    """
    Find imports that are not import package.
    """
    for node in source.find(*style_tree.IMPORTS):
        if isinstance(node, ast.ImportFrom):
            yield node.lineno, "from ... import, write import and the whole name"
        elif len(node.names) > 1:
            yield node.lineno, "two imports on one line"
        if any(name.asname for name in node.names):
            yield node.lineno, "import with another name"


def check_import_order(source: style_source.Source) -> style_source.Places:
    """
    Check that the imports stand at the top in two sorted groups.
    """
    imports = [node for node in source.tree.body if isinstance(node, style_tree.IMPORTS)]
    order = [_get_import_order(source=source, node=node) for node in imports]
    if order != sorted(order):
        yield imports[0].lineno, "the imports are not sorted: Python first, then the own"
    for previous, node in zip(imports, imports[1:]):
        gap = node.lineno - previous.end_lineno > 1
        first = _get_import_order(source=source, node=previous)
        second = _get_import_order(source=source, node=node)
        if gap != (first[0] != second[0]):
            yield node.lineno, "one blank line stands between Python and the own modules"

    # nothing may stand above an import
    others = [
        node
        for node in source.tree.body
        if node not in imports and not format_python.is_docstring(node)
    ]
    for node in source.find(*style_tree.IMPORTS):
        if node not in imports or (others and node.lineno > others[0].lineno):
            yield node.lineno, "import that is not at the top of the file"


def _get_import_order(source: style_source.Source, node: ast.AST) -> tuple[bool, str]:
    """
    Get what the imports are sorted by: whether the module is an own one, and its name.
    """
    name = style_tree.list_imported(node)[0]

    # expose the pair
    return style_source.is_own_module(source=source, name=name), name


def check_import_origin(source: style_source.Source) -> style_source.Places:
    """
    Find modules that do not come with every Python.
    """
    own = {module.split(".")[0] for module in source.modules} | {""}
    for node in source.find(*style_tree.IMPORTS):
        for name in style_tree.list_imported(node):
            first = name.split(".")[0]
            if first in SYSTEM_MODULES:
                yield node.lineno, f"not every system has the module {first}"
            elif first not in own and first not in sys.stdlib_module_names:
                yield node.lineno, f"{first} is no module of Python or of this project"
    for node in source.find(ast.Attribute):
        if style_tree.get_name(node) == "sys.path":
            yield node.lineno, "sys.path, a project uses only its own folder"


def check_unused_imports(source: style_source.Source) -> style_source.Places:
    """
    Find imports that nobody uses.
    """
    nodes = source.find(ast.Name, ast.Attribute)
    used_names = {style_tree.get_name(node) for node in nodes} | {"*"}
    for node in source.find(*style_tree.IMPORTS):
        for name in node.names:
            if (name.asname or name.name) not in used_names:
                yield node.lineno, f"nobody uses {name.asname or name.name}"
