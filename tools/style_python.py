"""
Check the Python files against the rules of docs/STYLE-PYTHON.md, used by check_style.py.

Every rule has one function, the table CHECKS at the end names them.
A function gives the row and the message of each place that breaks its rule.
"""

import ast
import builtins
import collections.abc
import dataclasses
import difflib
import filecmp
import io
import keyword
import os
import re
import sys
import tokenize
import warnings

import format_python

LINE_LENGTH = 120

FUNCTIONS = (ast.FunctionDef, ast.AsyncFunctionDef)
DEFINITIONS = FUNCTIONS + (ast.ClassDef,)
IMPORTS = (ast.Import, ast.ImportFrom)
COLLECTIONS = (ast.List, ast.Dict, ast.Set, ast.ListComp, ast.DictComp, ast.SetComp)
COMPREHENSIONS = (ast.ListComp, ast.DictComp, ast.SetComp, ast.GeneratorExp)
LEAVING = (ast.Return, ast.Raise, ast.Continue, ast.Break)

SNAKE_CASE = re.compile(r"_?[a-z][a-z0-9_]*|_")
PASCAL_CASE = re.compile(r"_?[A-Z][A-Za-z0-9]*")
UPPER_CASE = re.compile(r"_?[A-Z][A-Z0-9_]*")

# names that a class of the standard library asks for
FOREIGN_NAMES = re.compile(r"(setUp|tearDown)(Class|Module)?|asyncSetUp|asyncTearDown|maxDiff|do_[A-Z]+")

# methods that unittest runs itself
FIXTURES = ("setUp", "tearDown", "setUpClass", "tearDownClass", "asyncSetUp", "asyncTearDown")

# modules of the standard library that not every system has
SYSTEM_MODULES = ("curses", "fcntl", "grp", "msvcrt", "nt", "posix", "pty", "pwd", "readline", "resource", "syslog",
                  "termios", "tkinter", "tty", "turtle", "winreg", "winsound")

ABBREVIATIONS = ("arr", "btn", "buf", "cfg", "cnt", "ctx", "idx", "img", "len", "max", "min", "msg", "num", "obj",
                 "ptr", "res", "str", "tmp", "val")

# names of one letter that everybody knows, _ is a value that nobody needs
SHORT_NAMES = ("x", "y", "_")

# what a named tuple offers to everybody, the _ only keeps it apart from the fields
TUPLE_NAMES = ("_asdict", "_fields", "_field_defaults", "_make", "_replace")

# methods that change a list, a dictionary or a set
CHANGING_METHODS = ("add", "append", "clear", "discard", "extend", "insert", "pop", "popitem", "remove", "update")

# comments that quiet a tool
QUIET_COMMENT = re.compile(r"noqa|type:\s*ignore|pylint:|pragma:|fmt:\s*(on|off|skip)|nosec")

# a capitalized ordinary word, acronyms and names stay allowed
CAPITALIZED_WORD = re.compile(r"([A-Z][a-z]+)([\s,.;:]|$)")

# words that always have a capital letter, the names in the code of a file are allowed there too
PROPER_NAMES = ("Python", "Windows", "Linux", "Ubuntu", "Unix", "Unicode", "Enter", "Celsius", "Fahrenheit", "English",
                "Turkish", "German", "French", "Spanish", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday",
                "Saturday", "Sunday", "January", "February", "March", "April", "May", "June", "July", "August",
                "September", "October", "November", "December")

TWO_SENTENCES = re.compile(r"[a-z0-9)\]\"]\.\s+[A-Z]")

# what a check gives: the row and the message of every finding
Places = collections.abc.Iterator[tuple[int, str]]


@dataclasses.dataclass(order=True, frozen=True)
class Finding:
    """
    One place that breaks a rule.
    """

    path: str
    row: int
    rule: str
    message: str


class Source:
    """
    One Python file with its lines, its comments and its tree.
    """

    def __init__(self, root: str, path: str) -> None:
        with open(os.path.join(root, path), encoding="utf-8", newline="") as file:
            self.original_text = file.read()
        self.root = root
        self.path = path
        self.text = self.original_text.replace("\r\n", "\n")
        self.lines = self.text.split("\n")
        self.name = os.path.basename(path).removesuffix(".py")
        self.project = get_project(path=path)
        self.is_test = self.name.startswith("test_") or "tests" in path.split("/")

        # the tree, every node knows the node around it
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            self.tree = ast.parse(self.text)
        self.nodes = list(ast.walk(self.tree))
        self.parents: dict[ast.AST, ast.AST] = {}
        for node in self.nodes:
            self.parents.update(dict.fromkeys(ast.iter_child_nodes(node), node))

        # the comments, and the rows inside brackets and texts of several lines
        self.comments: dict[int, str] = {}
        self.inner_rows: set[int] = set()
        depth = 0
        first_row = 0
        for token in format_python.read_tokens(self.text):
            if token.kind == "COMMENT":
                self.comments[token.first_row] = token.text
            elif token.kind == "STRING":
                self.inner_rows.update(range(token.first_row + 1, token.last_row + 1))
            elif token.text in format_python.OPENING_BRACKETS:
                first_row = token.first_row if depth == 0 else first_row
                depth += 1
            elif token.text in format_python.CLOSING_BRACKETS:
                depth -= 1
                if depth == 0:
                    self.inner_rows.update(range(first_row + 1, token.last_row + 1))

        # the modules of the project and the names that this file imports
        self.modules = list_modules(root=root, project=self.project)
        self.imported_names: set[str] = set()
        for node in self.find(*IMPORTS):
            self.imported_names.update(name.asname or name.name.split(".")[0] for name in node.names)

    def find(self, *kinds: type) -> list:
        """
        Find all nodes of some kinds.
        """
        return [node for node in self.nodes if isinstance(node, kinds)]

    def find_function(self, node: ast.AST) -> ast.AST | None:
        """
        Find the function around a node, None outside of all functions.
        """
        while node in self.parents:
            node = self.parents[node]
            if isinstance(node, FUNCTIONS):
                return node
        return None

    def find_class(self, node: ast.AST) -> ast.ClassDef | None:
        """
        Find the class around a node, None outside of all classes.
        """
        while node in self.parents:
            node = self.parents[node]
            if isinstance(node, ast.ClassDef):
                return node
        return None

    def get_line(self, row: int) -> str:
        """
        Get a line by its row, an empty text outside of the file.
        """
        return self.lines[row - 1] if 1 <= row <= len(self.lines) else ""

    def is_alone(self, row: int) -> bool:
        """
        Tell whether a line holds only a comment.
        """
        return row in self.comments and self.get_line(row).lstrip().startswith("#")


def get_project(path: str) -> str:
    """
    Get the folder of the project that a file belongs to.
    """
    folder, _, rest = path.partition("/")
    name, separator, _ = rest.partition("/")
    return f"{folder}/{name}" if separator else folder


def list_modules(root: str, project: str) -> list[str]:
    """
    List the modules of a project with their packages, for example shelf.book.
    """
    modules: list[str] = []
    base = os.path.join(root, project)
    for folder, folders, names in os.walk(base):
        folders[:] = sorted(name for name in folders if name != "__pycache__")
        package = os.path.relpath(folder, base).replace(os.sep, ".").strip(".")
        for name in sorted(names):
            if name.endswith(".py"):
                module = "" if name == "__init__.py" else name.removesuffix(".py")
                modules.append(".".join(part for part in (package, module) if part))
    return modules


def get_name(node: ast.AST | None) -> str:
    """
    Get the name of a function or a variable with its points, an empty text for everything else.
    """
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        owner = get_name(node.value)
        return f"{owner}.{node.attr}" if owner else ""
    return ""


def get_called_name(node: ast.AST) -> str:
    """
    Get the name of the function that a call uses, an empty text for everything else.
    """
    return get_name(node.func) if isinstance(node, ast.Call) else ""


def get_row(node: ast.AST) -> int:
    """
    Get the row of a node.
    """
    return node.lineno


def is_guard(statement: ast.AST) -> bool:
    """
    Tell whether a statement is if __name__ == "__main__".
    """
    return isinstance(statement, ast.If) and ast.unparse(statement.test) == "__name__ == '__main__'"


def is_empty_collection(node: ast.AST | None) -> bool:
    """
    Tell whether a value is a new empty list, dictionary or set, also one of the module collections.
    """
    if isinstance(node, ast.Call):
        name = get_name(node.func).removeprefix("collections.")
        is_empty = name in ("list", "dict", "set", "deque", "Counter", "OrderedDict") and not node.args
        return (is_empty or (name == "defaultdict" and len(node.args) < 2)) and not node.keywords
    return isinstance(node, (ast.List, ast.Dict)) and ast.unparse(node) in ("[]", "{}")


def is_constant(node: ast.AST, *kinds: type) -> bool:
    """
    Tell whether a node is a value of some kinds that is written in the code, True and False are no numbers.
    """
    return isinstance(node, ast.Constant) and type(node.value) in kinds


def is_test_case(node: ast.AST | None) -> bool:
    """
    Tell whether a class holds tests.
    """
    return isinstance(node, ast.ClassDef) and any(get_name(base).endswith("TestCase") for base in node.bases)


def get_bases(node: ast.ClassDef) -> list[str]:
    """
    Get the names of the classes that a class is made from, without object and TestCase.
    """
    names = [ast.unparse(base) for base in node.bases]
    return [name for name in names if name != "object" and not name.endswith("TestCase")]


def is_foreign_parameter(source: Source, node: ast.AST) -> bool:
    """
    Tell whether a parameter belongs to a method that a class of the standard library may have named.
    """
    if not isinstance(node, ast.arg):
        return False
    owner = source.parents.get(source.find_function(node))
    names = [name for name in get_bases(owner) if "." in name] if isinstance(owner, ast.ClassDef) else []
    return any(not is_own_module(source=source, name=name) for name in names)


def list_parameters(function: ast.AST) -> list[ast.arg]:
    """
    List all parameters of a function.
    """
    arguments = function.args
    others = [argument for argument in (arguments.vararg, arguments.kwarg) if argument is not None]
    return arguments.posonlyargs + arguments.args + arguments.kwonlyargs + others


def list_new_names(source: Source) -> list[tuple[int, str, ast.AST]]:
    """
    List the names that a file gives to its functions, classes, parameters and variables: row, name and node.
    Names that Python itself asks for are left out.
    """
    names: list[tuple[int, str, ast.AST]] = []
    for node in source.nodes:
        if isinstance(node, DEFINITIONS):
            names.append((node.lineno, node.name, node))
        elif isinstance(node, ast.arg):
            names.append((node.lineno, node.arg, node))
        elif isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store):
            names.append((node.lineno, node.id, node))
        elif isinstance(node, ast.Attribute) and isinstance(node.ctx, ast.Store):
            names.append((node.lineno, node.attr, node))
        elif isinstance(node, ast.ExceptHandler) and node.name is not None:
            names.append((node.lineno, node.name, node))
    return [part for part in names if not re.fullmatch(r"__\w+__", part[1]) and not FOREIGN_NAMES.fullmatch(part[1])]


def find_docstring(node: ast.AST) -> ast.stmt | None:
    """
    Find the docstring of a module, a class or a function.
    """
    return node.body[0] if node.body and format_python.is_docstring(node.body[0]) else None


def is_leaving(block: list[ast.stmt]) -> bool:
    """
    Tell whether the program never comes to the line after a block of a function.
    """
    last = block[-1] if block else None
    if isinstance(last, (ast.Return, ast.Raise)):
        return True
    if isinstance(last, ast.If):
        return is_leaving(last.body) and is_leaving(last.orelse)
    if isinstance(last, ast.With):
        return is_leaving(last.body)
    if isinstance(last, ast.Try):
        blocks = [last.orelse or last.body] + [handler.body for handler in last.handlers]
        return is_leaving(last.finalbody) or all(is_leaving(part) for part in blocks)
    if isinstance(last, ast.Match):
        pattern = last.cases[-1].pattern
        has_rest = isinstance(pattern, ast.MatchAs) and pattern.pattern is None
        return has_rest and all(is_leaving(case.body) for case in last.cases)
    if isinstance(last, ast.For):
        return is_leaving(last.orelse) and not any(isinstance(node, ast.Break) for node in ast.walk(last))
    is_endless = isinstance(last, ast.While) and is_constant(last.test, bool)
    return is_endless and not any(isinstance(node, ast.Break) for node in ast.walk(last))


def compare_layout(source: Source, new_text: str) -> Places:
    """
    Compare a file with the text that the formatter makes of it.
    """
    old_lines, new_lines = source.text.split("\n"), new_text.split("\n")
    matcher = difflib.SequenceMatcher(None, old_lines, new_lines, autojunk=False)
    for kind, first, last, new_first, new_last in matcher.get_opcodes():
        if kind == "replace" and new_last - new_first == 1 and old_lines[first].strip() != new_lines[new_first].strip():
            yield first + 1, f"the formatter writes: {new_lines[new_first].strip()}"
        elif kind != "equal":
            yield first + 1, f"the layout differs from the formatter in {max(1, last - first)} lines"


def check_spaces(source: Source) -> Places:
    """
    Compare the spaces and the indentation.
    """
    # the formatter for spaces also ends the lines, which is the work of the next check
    new_text = format_python.format_spaces(source.text)
    old_text = "\n".join(line.rstrip() for line in source.lines).rstrip("\n") + "\n"
    if new_text != old_text:
        yield from compare_layout(source=source, new_text=new_text)


def check_blank_lines(source: Source) -> Places:
    """
    Compare the blank lines and the line ends.
    """
    if source.text != source.original_text:
        yield 1, "the lines end with CR LF"
    elif source.text.strip():
        yield from compare_layout(source=source, new_text=format_python.format_blank_lines(source.text))


def check_quotes(source: Source) -> Places:
    """
    Compare the quotes.
    """
    yield from compare_layout(source=source, new_text=format_python.format_quotes(source.text))


def check_line_length(source: Source) -> Places:
    """
    Find lines that are too long.
    """
    for row, line in enumerate(source.lines, start=1):
        if len(line) > LINE_LENGTH:
            yield row, f"the line has {len(line)} columns, {LINE_LENGTH} are allowed"


def check_one_statement(source: Source) -> Places:
    """
    Find lines with more than one statement and lines that go on after a backslash.
    """
    rows: set[int] = set()
    for node in source.find(ast.stmt):
        if node.lineno in rows:
            yield node.lineno, "two statements on one line"
        rows.add(node.lineno)
    for row, line in enumerate(source.lines, start=1):
        if re.match(r"\s*(else|try|finally|except\b.*):\s*[^#\s]", line) and row not in source.inner_rows:
            yield row, "two statements on one line"
        if line.endswith("\\") and row not in source.comments and row + 1 not in source.inner_rows:
            yield row, "line that goes on after a backslash, use brackets"
    for token in tokenize.generate_tokens(io.StringIO(source.text).readline):
        if token.string == ";" and token.type == tokenize.OP:
            yield token.start[0], "semicolon"


def check_split_calls(source: Source) -> Places:
    """
    Find calls and definitions of several lines that do not give every value or the last bracket its own line.
    """
    openings: list[format_python.Token] = []
    tokens = format_python.read_tokens(source.text)
    for previous, token in zip(tokens, tokens[1:]):
        if previous.kind == "OP" and previous.text in format_python.OPENING_BRACKETS:
            openings.append(token)
        if token.kind == "OP" and token.text in format_python.CLOSING_BRACKETS:
            is_hanging = openings.pop().kind in ("NL", "COMMENT")
            if is_hanging and previous.kind != "NL":
                yield token.first_row, "the bracket of a call that starts on the next line has its own line"
    for node in source.find(ast.Call, *FUNCTIONS):
        if isinstance(node, ast.Call):
            rows = [value.lineno for value in node.args + node.keywords]
        else:
            rows = [value.lineno for value in list_parameters(node)]
        if len(set(rows)) not in (0, 1, len(rows)):
            yield node.lineno, "the values stand on several lines, but not each one on its own"


def check_file_name(source: Source) -> Places:
    """
    Check the name of the file.
    """
    if source.name == "__init__":
        folder = os.path.basename(os.path.dirname(source.path))
        if folder in sys.stdlib_module_names:
            yield 1, f"the folder has the name of the module {folder} of Python"
        return
    if source.name == "__main__":
        return
    if not re.fullmatch(r"[a-z][a-z0-9_]*", source.name):
        yield 1, "the file name is not in lower case with _ between the words"
    elif source.name in sys.stdlib_module_names:
        yield 1, f"the file has the name of the module {source.name} of Python"


def check_module_docstring(source: Source) -> Places:
    """
    Check that a file starts with its docstring.
    """
    if source.name != "__init__" and not source.is_test and find_docstring(source.tree) is None:
        yield 1, "file without a docstring"


def check_top_level(source: Source) -> Places:
    """
    Check that a file holds only definitions outside of its functions.
    """
    for statement in source.tree.body:
        if isinstance(statement, DEFINITIONS + IMPORTS) or is_guard(statement) or format_python.is_docstring(statement):
            continue
        if isinstance(statement, ast.TypeAlias):
            continue
        if not isinstance(statement, (ast.Assign, ast.AnnAssign)):
            yield statement.lineno, "code outside of the functions"
            continue
        targets = statement.targets if isinstance(statement, ast.Assign) else [statement.target]
        if not is_hint(statement) and not all(UPPER_CASE.fullmatch(get_name(target)) for target in targets):
            yield statement.lineno, "variable outside of the functions"


def check_guard(source: Source) -> Places:
    """
    Check main and the guard at the end of the file.
    """
    body = source.tree.body
    guards = [statement for statement in body if is_guard(statement)]
    functions = [statement for statement in body if isinstance(statement, FUNCTIONS)]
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


def check_first_line(source: Source) -> Places:
    """
    Find lines at the start that only a system or an old Python needs.
    """
    if source.text.startswith("﻿"):
        yield 1, "the file starts with a byte order mark"
    for row in (1, 2):
        if re.match(r"#!|#.*coding[:=]", source.get_line(row)):
            yield row, "line for the system or for the encoding"


def check_init(source: Source) -> Places:
    """
    Check that an __init__.py holds no code.
    """
    if source.name == "__init__":
        for statement in source.tree.body:
            if not format_python.is_docstring(statement):
                yield statement.lineno, "code in __init__.py"


def check_import_form(source: Source) -> Places:
    """
    Find imports that are not import package.
    """
    for node in source.find(*IMPORTS):
        if isinstance(node, ast.ImportFrom):
            yield node.lineno, "from ... import, write import and the whole name"
        elif len(node.names) > 1:
            yield node.lineno, "two imports on one line"
        if any(name.asname for name in node.names):
            yield node.lineno, "import with another name"


def check_import_order(source: Source) -> Places:
    """
    Check that the imports stand at the top: the standard library, a blank line, the own modules, both sorted.
    """
    imports = [(node, list_imported(node)[0]) for node in source.tree.body if isinstance(node, IMPORTS)]
    order = [(is_own_module(source=source, name=name), name) for _, name in imports]
    if order != sorted(order):
        yield imports[0][0].lineno, "the imports are not sorted: first the standard library, then the own modules"
    for (previous, first), (node, second) in zip(imports, imports[1:]):
        has_gap = node.lineno - previous.end_lineno > 1
        is_new_group = is_own_module(source=source, name=first) != is_own_module(source=source, name=second)
        if has_gap != is_new_group:
            yield node.lineno, "one blank line stands between the standard library and the own modules, and no other"
    others = [statement for statement in source.tree.body if not isinstance(statement, IMPORTS)
              and not format_python.is_docstring(statement)]
    for node in source.find(*IMPORTS):
        if node not in source.tree.body or (others and node.lineno > others[0].lineno):
            yield node.lineno, "import that is not at the top of the file"


def list_imported(node: ast.Import | ast.ImportFrom) -> list[str]:
    """
    List the modules that an import names, a point stands for the own package.
    """
    if isinstance(node, ast.Import):
        return [name.name for name in node.names]
    return ["." if node.level > 0 else node.module]


def is_own_module(source: Source, name: str) -> bool:
    """
    Tell whether a name belongs to a module of the project.
    """
    return name.startswith(".") or any(module.split(".")[0] == name.split(".")[0] for module in source.modules)


def check_import_origin(source: Source) -> Places:
    """
    Find modules that do not come with every Python.
    """
    for node in source.find(*IMPORTS):
        for name in list_imported(node):
            first = name.split(".")[0]
            if first in SYSTEM_MODULES:
                yield node.lineno, f"not every system has the module {first}"
            elif first not in sys.stdlib_module_names and not is_own_module(source=source, name=name):
                yield node.lineno, f"{first} is no module of Python or of this project"
    for node in source.find(ast.Attribute):
        if get_name(node) == "sys.path":
            yield node.lineno, "sys.path, a project uses only its own folder"


def check_unused_imports(source: Source) -> Places:
    """
    Find imports that nobody uses.
    """
    used = {get_name(node) for node in source.find(ast.Name, ast.Attribute)}
    for node in source.find(*IMPORTS):
        for name in node.names:
            if (name.asname or name.name) not in used | {"*"}:
                yield node.lineno, f"nobody uses {name.asname or name.name}"


def check_hints(source: Source) -> Places:
    """
    Check that the parameters and the result of every function have a type hint.
    """
    for function in source.find(*FUNCTIONS):
        parameters = list_parameters(function)
        decorators = [get_name(decorator) for decorator in function.decorator_list]
        if isinstance(source.parents[function], ast.ClassDef) and "staticmethod" not in decorators:
            parameters = parameters[1:]
        for parameter in parameters:
            if parameter.annotation is None:
                yield parameter.lineno, f"the parameter {parameter.arg} has no type hint"
        if function.returns is None:
            yield function.lineno, f"the result of {function.name} has no type hint"


def check_variable_hints(source: Source) -> Places:
    """
    Find variables with a type hint that they do not need.
    """
    for node in source.find(ast.AnnAssign):
        if not isinstance(source.parents[node], ast.ClassDef) and not is_empty_collection(node.value):
            yield node.lineno, "type hint of a variable that is no empty list, dictionary or set"


def check_docstrings(source: Source) -> Places:
    """
    Check that every function and class has a docstring, tests need none.
    """
    for node in source.find(*DEFINITIONS):
        is_special = node.name.startswith("__") and node.name.endswith("__") or is_setter(node)
        if not source.is_test and not is_special and find_docstring(node) is None:
            yield node.lineno, f"{node.name} has no docstring"


def is_setter(node: ast.AST) -> bool:
    """
    Tell whether a method sets a property, its description stands at the property.
    """
    decorators = [get_name(decorator) for decorator in node.decorator_list]
    return any(name.endswith((".setter", ".deleter")) for name in decorators)


def check_docstring_form(source: Source) -> Places:
    """
    Check that a docstring has its quotes on own lines and one sentence on each line between them.
    """
    for node in source.find(ast.Module, *DEFINITIONS):
        docstring = find_docstring(node)
        if docstring is None:
            continue
        first, last = docstring.lineno, docstring.end_lineno
        indentation = docstring.col_offset
        if first == last or source.get_line(first).strip() != '"""' or source.get_line(last).strip() != '"""':
            yield first, 'the """ do not stand on their own lines'
            continue
        if source.get_line(first + 1).strip() == "" or source.get_line(last - 1).strip() == "":
            yield first, "blank line at the edge of a docstring"
        if re.match(r"[a-z]+ ", source.get_line(first + 1).strip()):
            yield first + 1, "the first sentence starts with a small letter"
        for row in range(first + 1, last):
            line = source.get_line(row)[indentation:]
            if line == "" or line.startswith(" "):
                continue
            if not re.search(r"[.!?:]$", line):
                yield row, "sentence without a full stop"
            elif TWO_SENTENCES.search(line):
                yield row, "two sentences on one line"


def check_defaults(source: Source) -> Places:
    """
    Find default values that all calls would share.
    """
    for function in source.find(*FUNCTIONS, ast.Lambda):
        for default in function.args.defaults + function.args.kw_defaults:
            if isinstance(default, COLLECTIONS) or is_empty_collection(default):
                yield default.lineno, "all calls would share this default value, use None"


def list_signatures(tree: ast.Module, prefix: str) -> set[str]:
    """
    List the functions and classes of a module that can get their values by name.
    """
    names: set[str] = set()
    for node in tree.body:
        if isinstance(node, ast.ClassDef):
            has_values = node.decorator_list or "__init__" in [method.name for method in list_methods(node)]
        else:
            has_values = isinstance(node, FUNCTIONS) and node.args.vararg is None and not node.args.posonlyargs
        if has_values:
            names.add(prefix + node.name)
    return names


def check_keywords(source: Source) -> Places:
    """
    Find calls of own functions and classes with several values and without their names.
    """
    names = list_signatures(tree=source.tree, prefix="")
    for node in source.find(ast.Import):
        for module in (name.name for name in node.names if name.name in source.modules):
            path = get_module_path(source=source, module=module)
            names |= list_signatures(tree=read_tree(path), prefix=module + ".")
    for call in source.find(ast.Call):
        is_starred = any(isinstance(value, ast.Starred) for value in call.args)
        if get_name(call.func) in names and len(call.args) > 1 and not is_starred:
            yield call.lineno, f"{get_name(call.func)} gets several values without their names"


def read_tree(path: str) -> ast.Module:
    """
    Read the tree of another file of the project, an empty one when Python does not understand the file.
    """
    try:
        with open(path, encoding="utf-8") as file, warnings.catch_warnings():
            warnings.simplefilter("ignore")
            return ast.parse(file.read())
    except (SyntaxError, UnicodeDecodeError):
        return ast.Module(body=[], type_ignores=[])


def check_early_leaving(source: Source) -> Places:
    """
    Find an else after a block that has left the function or the loop.
    """
    for node in source.find(ast.If):
        if node.orelse and isinstance(node.body[-1], LEAVING):
            is_elif = source.get_line(node.orelse[0].lineno).lstrip().startswith("elif")
            row = node.orelse[0].lineno
            while not is_elif and not re.match(r"\s*else\b", source.get_line(row)):
                row -= 1
            yield row, "else or elif after the function or the loop was left"


def check_returns(source: Source) -> Places:
    """
    Find functions that return a value only sometimes.
    """
    for function in source.find(*FUNCTIONS):
        returns = [node for node in source.find(ast.Return) if source.find_function(node) is function]
        if not any(node.value is not None for node in returns):
            continue
        for node in returns:
            if node.value is None:
                yield node.lineno, "return without a value in a function that returns values"
        if not is_leaving(function.body):
            yield function.lineno, f"{function.name} returns a value, but not at its end"


def check_globals(source: Source) -> Places:
    """
    Find functions that change variables outside of them.
    """
    for node in source.find(ast.Global, ast.Nonlocal):
        yield node.lineno, "the function changes a variable outside of it"


def check_double_names(source: Source) -> Places:
    """
    Find definitions that silently replace another one.
    """
    for owner in source.find(ast.Module, ast.ClassDef):
        names: set[str] = set()
        for node in owner.body:
            if isinstance(node, DEFINITIONS) and (isinstance(node, ast.ClassDef) or not node.decorator_list):
                if node.name in names:
                    yield node.lineno, f"{node.name} is defined twice, the first one is lost"
                names.add(node.name)


def check_comment_form(source: Source) -> Places:
    """
    Check that a comment is one short line in lower case without a full stop.
    """
    # a name or a text of the code may start a comment: Book, "Ada"
    names = set(PROPER_NAMES) | set(keyword.kwlist) | {name for _, name, _ in list_new_names(source)}
    for node in source.find(ast.Name, ast.Attribute):
        names.update(get_name(node).split("."))
    names.update(str(node.value) for node in source.find(ast.Constant))
    for row, comment in source.comments.items():
        text = comment.lstrip("#").strip()
        if QUIET_COMMENT.match(text) or re.fullmatch(r"-{3,} .+ -{3,}", text):
            continue
        if text == "":
            yield row, "empty comment"
        elif re.search(r"[.;:]$", text) and "http" not in text:
            yield row, "comment ends with punctuation"
        else:
            capitalized = CAPITALIZED_WORD.match(re.sub(r"^NOTE: ", "", text))
            if capitalized is not None and capitalized.group(1) not in names:
                yield row, "comment starts with a capital letter"
        if source.is_alone(row) and source.is_alone(row - 1):
            yield row, "comment has more than one line"


def check_comment_place(source: Source) -> Places:
    """
    Check that a comment stands at the start of a block or after a blank line, directly above its code.
    """
    docstring_rows = [docstring.end_lineno for docstring in map(find_docstring, source.find(ast.Module, *DEFINITIONS))
                      if docstring is not None]
    for row in source.comments:
        if not source.is_alone(row) or row in source.inner_rows or source.is_alone(row - 1):
            continue
        above = source.get_line(row - 1)
        if above != "" and not re.search(r":\s*(#.*)?$", above) and row - 1 not in docstring_rows:
            yield row, "comment follows code without a blank line"
        if source.get_line(row + 1) == "" and not re.search(r"-{3}$", source.get_line(row)):
            yield row, "comment is followed by a blank line"


def check_block_comments(source: Source) -> Places:
    """
    Check that every block of statements after a blank line starts with a comment.
    """
    inner_ends = {node.end_lineno + 1 for node in source.find(*FUNCTIONS)}
    for node in source.find(ast.stmt):
        is_module = isinstance(source.parents[node], ast.Module)
        if isinstance(node, DEFINITIONS + IMPORTS) or isinstance(source.parents[node], ast.ClassDef) or is_guard(node):
            continue
        targets = node.targets if isinstance(node, ast.Assign) else [getattr(node, "target", None)]
        if is_module and all(UPPER_CASE.fullmatch(get_name(target)) for target in targets):
            continue

        # the blank line after a function inside a function is not the choice of its writer
        if not is_module and node.lineno - 1 in inner_ends:
            continue
        if node.lineno > 1 and source.get_line(node.lineno - 1) == "" and not format_python.is_docstring(node):
            yield node.lineno, "block without a comment"


def check_comment_words(source: Source) -> Places:
    """
    Find comments about open work and comments that quiet a tool.
    """
    for row, comment in source.comments.items():
        if re.search(r"\b(TODO|FIXME|XXX)\b", comment):
            yield row, "open work belongs to the issues, not to the code"
        if QUIET_COMMENT.match(comment.lstrip("# ")):
            yield row, "comment that quiets a tool, repair the code"


def check_trailing_comments(source: Source) -> Places:
    """
    Find comments behind code, only constants and the fields of a class have one.
    """
    allowed_rows: set[int] = set()
    for node in source.find(ast.Assign, ast.AnnAssign):
        target = node.targets[0] if isinstance(node, ast.Assign) else node.target
        if isinstance(source.parents[node], ast.ClassDef) or UPPER_CASE.fullmatch(get_name(target)):
            allowed_rows.update(range(node.lineno, node.end_lineno + 1))
    for row in source.comments:
        if not source.is_alone(row) and row not in allowed_rows:
            yield row, "comment behind the code, write it above"


def check_name_case(source: Source) -> Places:
    """
    Check snake_case, PascalCase and UPPER_CASE.
    """
    for row, name, node in list_new_names(source):
        name = name.lstrip("_") or "_"
        if isinstance(node, ast.ClassDef):
            if not PASCAL_CASE.fullmatch(name) or (UPPER_CASE.fullmatch(name) and len(name) > 1):
                yield row, f"the class {name} is not in PascalCase"
        elif not SNAKE_CASE.fullmatch(name):
            is_outside = isinstance(node, ast.Name) and source.find_function(node) is None
            is_type = PASCAL_CASE.fullmatch(name) and is_hint(source.parents.get(node))
            if not is_outside or not (UPPER_CASE.fullmatch(name) or is_type):
                yield row, f"{name} is not in snake_case"


def is_hint(node: ast.AST | None) -> bool:
    """
    Tell whether a statement gives a name to a type.
    """
    if isinstance(node, ast.TypeAlias):
        return True
    is_type = isinstance(node, ast.Assign) and isinstance(node.value, (ast.Subscript, ast.BinOp))
    return is_type or (isinstance(node, ast.Assign) and get_called_name(node.value) == "collections.namedtuple")


def check_words(source: Source) -> Places:
    """
    Find shortened words and names of one letter.
    """
    for row, name, node in list_new_names(source):
        if is_foreign_parameter(source=source, node=node):
            continue
        words = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", "_", name).lower().strip("_").split("_")
        shortened = [word for word in words if word in ABBREVIATIONS]
        if shortened:
            yield row, f"{shortened[0]} in {name} is no full word"
        elif len(name) == 1 and name not in SHORT_NAMES:
            yield row, f"the name {name} says nothing"


def check_hidden_names(source: Source) -> Places:
    """
    Find names that hide a function of Python or an imported module.
    """
    for row, name, node in list_new_names(source):
        if isinstance(node, ast.Attribute) or isinstance(source.parents.get(node), ast.ClassDef):
            continue
        if is_foreign_parameter(source=source, node=node):
            continue
        if isinstance(node, ast.Name) and isinstance(source.parents.get(source.parents[node]), ast.ClassDef):
            continue
        if hasattr(builtins, name) and name != "_" and not name.startswith("__"):
            yield row, f"{name} hides the {name} of Python"
        elif name in source.imported_names:
            yield row, f"{name} hides the module {name}"


def check_constants(source: Source) -> Places:
    """
    Find constants that get a second value.
    """
    seen: set[tuple[ast.AST | None, str]] = set()
    for node in sorted(source.find(ast.Name, ast.Attribute), key=get_row):
        name = get_name(node)
        if not isinstance(node.ctx, ast.Store) or not UPPER_CASE.fullmatch(name.split(".")[-1]):
            continue

        # two classes may use the same name
        place = (source.find_class(node), name)
        is_changed = isinstance(source.parents[node], ast.AugAssign) or place in seen
        if is_changed or name.split(".")[0] in source.imported_names:
            yield node.lineno, f"the constant {name} gets another value"
        seen.add(place)


def check_private_names(source: Source) -> Places:
    """
    Find private names with two lines at the start.
    """
    for row, name, _ in list_new_names(source):
        if re.fullmatch(r"__\w*[^_]_?", name):
            yield row, f"{name} starts with two _, one is enough"


def check_questions(source: Source) -> Places:
    """
    Check that a function with a name like is_empty returns True or False, and that no question starts otherwise.
    """
    for function in source.find(*FUNCTIONS):
        if re.match(r"_?(has|can|should)_", function.name) and get_name(function.returns) == "bool":
            yield function.lineno, f"{function.name} is a question, its name starts with is_"
        if function.name.startswith("is_") and function.returns is not None and get_name(function.returns) != "bool":
            yield function.lineno, f"{function.name} does not return bool"


def check_text_values(source: Source) -> Places:
    """
    Find texts that are put together without an f-string.
    """
    for node in source.find(ast.BinOp, ast.Call, ast.JoinedStr):
        if isinstance(node, ast.JoinedStr):
            is_part = isinstance(source.parents[node], ast.FormattedValue)
            if not is_part and not any(isinstance(value, ast.FormattedValue) for value in node.values):
                yield node.lineno, "f-string without a value"
        elif isinstance(node, ast.Call):
            is_format = isinstance(node.func, ast.Attribute) and node.func.attr == "format"
            if is_format and is_constant(node.func.value, str):
                yield node.lineno, "format() on a text, write an f-string"
        elif isinstance(node.op, ast.Mod) and is_constant(node.left, str):
            yield node.lineno, "% on a text, write an f-string"
        elif isinstance(node.op, ast.Add) and "str" in [get_called_name(node.left), get_called_name(node.right)]:
            yield node.lineno, "+ with str(), write an f-string"


def list_pairs(node: ast.Compare) -> list[tuple[ast.expr, ast.cmpop, ast.expr]]:
    """
    List the comparisons of a chain: the left side, the operator and the right side.
    """
    values = [node.left] + node.comparators
    return list(zip(values, node.ops, node.comparators))


def check_comparisons(source: Source) -> Places:
    """
    Check comparisons with None, True and False.
    """
    for node in source.find(ast.Compare):
        for left, operator, right in list_pairs(node):
            has_none = is_constant(left, type(None)) or is_constant(right, type(None))
            if is_constant(left, bool) or is_constant(right, bool):
                yield node.lineno, "comparison with True or False"
            elif isinstance(operator, (ast.Eq, ast.NotEq)) and has_none:
                yield node.lineno, "None is compared with is or is not"
            elif isinstance(operator, (ast.Is, ast.IsNot)) and not has_none and isinstance(right, ast.Constant):
                yield node.lineno, "a value is compared with ==, not with is"


def check_choices(source: Source) -> Places:
    """
    Find conditions like answer == "y" or "Y", which are always true.
    """
    for node in source.find(ast.BoolOp):
        has_comparison = any(isinstance(value, ast.Compare) for value in node.values)
        if has_comparison and any(is_constant(value, str, int, float) for value in node.values):
            yield node.lineno, "a value alone is no condition, compare it too"


def check_emptiness(source: Source) -> Places:
    """
    Find comparisons that only ask whether something is empty.
    """
    for node in source.find(ast.Compare):
        for left, operator, right in list_pairs(node):
            is_length = get_called_name(left) == "len" and is_constant(right, int)
            is_border = is_length and right.value == 1 and isinstance(operator, (ast.GtE, ast.Lt))
            if is_border or (is_length and right.value == 0) or is_empty_collection(right):
                yield node.lineno, "write if items: or if not items:"
    for node in source.find(ast.If, ast.While, ast.IfExp):
        if get_called_name(node.test) == "len":
            yield node.test.lineno, "write if items: or if not items:"


def check_nesting(source: Source) -> Places:
    """
    Find choices and comprehensions that do too much on one line.
    """
    for node in source.find(ast.IfExp):
        if isinstance(source.parents[node], ast.IfExp):
            yield node.lineno, "if ... else inside if ... else"
    for node in source.find(*COMPREHENSIONS):
        if len(node.generators) > 1 or len(node.generators[0].ifs) > 1:
            yield node.lineno, "comprehension with more than one for or one if"


def check_lambdas(source: Source) -> Places:
    """
    Find functions without a name that get a name.
    """
    for node in source.find(ast.Assign, ast.AnnAssign):
        if isinstance(node.value, ast.Lambda):
            yield node.lineno, "lambda with a name, write def"


def check_indexes(source: Source) -> Places:
    """
    Find loops over the places of a list.
    """
    for node in source.find(ast.For, ast.comprehension):
        if re.fullmatch(r"range\((0, )?len\([^()]*\)\)", ast.unparse(node.iter)):
            yield node.iter.lineno, "loop over range(len()), use the items or enumerate"


def check_changes_in_loops(source: Source) -> Places:
    """
    Find loops that change the collection they go through.
    """
    for loop in source.find(ast.For):
        name = re.sub(r"\.(items|keys|values)\(\)$", "", ast.unparse(loop.iter))
        for node in ast.walk(ast.Module(body=loop.body, type_ignores=[])):
            is_change = (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
                         and node.func.attr in CHANGING_METHODS and ast.unparse(node.func.value) == name)
            targets = node.targets if isinstance(node, ast.Delete) else []
            is_deletion = name in [ast.unparse(part.value) for part in targets if isinstance(part, ast.Subscript)]
            if (is_change or is_deletion) and not is_followed_by_exit(source=source, node=node):
                yield node.lineno, f"the loop changes {name} while it goes through it"


def is_followed_by_exit(source: Source, node: ast.AST) -> bool:
    """
    Tell whether the block of a node leaves the loop or the function at its end.
    """
    while not isinstance(node, ast.stmt):
        node = source.parents[node]
    owner = source.parents[node]
    blocks = [getattr(owner, name, []) for name in ("body", "orelse", "finalbody")]
    return any(node in block and isinstance(block[-1], (ast.Break, ast.Return, ast.Raise)) for block in blocks)


def check_repeated_lists(source: Source) -> Places:
    """
    Find lists that hold the same inner list several times.
    """
    for node in source.find(ast.BinOp):
        for value in (node.left, node.right):
            items = value.elts if isinstance(value, ast.List) else []
            items = [item.left if isinstance(item, ast.BinOp) else item for item in items]
            has_inner = any(isinstance(item, COLLECTIONS) for item in items)
            if isinstance(node.op, ast.Mult) and has_inner:
                yield node.lineno, "* repeats the same inner list, build it in a loop"


def list_methods(node: ast.ClassDef) -> list[ast.AST]:
    """
    List the methods of a class.
    """
    return [part for part in node.body if isinstance(part, FUNCTIONS)]


def check_attributes(source: Source) -> Places:
    """
    Find attributes that a class gets after its __init__.
    """
    for owner in source.find(ast.ClassDef):
        starts = FIXTURES if is_test_case(owner) else ("__init__", "__post_init__")
        known = {name.id for name in ast.walk(owner) if isinstance(name, ast.Name)
                 and isinstance(source.parents.get(source.parents.get(name)), ast.ClassDef)}
        known |= {method.name for method in list_methods(owner)}

        # an __init__ that sets a property gives its value to the method behind it
        starts += tuple(method.name for method in list_methods(owner) if is_setter(method))
        later: list[ast.Attribute] = []
        for method in list_methods(owner):
            for node in ast.walk(method):
                if not isinstance(node, ast.Attribute) or not isinstance(node.ctx, ast.Store):
                    continue
                if get_name(node.value) == "self" and method.name in starts:
                    known.add(node.attr)
                elif get_name(node.value) == "self":
                    later.append(node)
        for node in later:
            if node.attr not in known and not get_bases(owner):
                yield node.lineno, f"the attribute {node.attr} is not made in __init__"


def list_private_names(owner: ast.ClassDef | None) -> set[str]:
    """
    List the private names that a class makes, none without a class.
    """
    names: set[str] = set()
    for node in ast.walk(owner) if owner is not None else ():
        if isinstance(node, FUNCTIONS):
            names.add(node.name)
        elif isinstance(node, (ast.Name, ast.Attribute)) and isinstance(node.ctx, ast.Store):
            is_own = isinstance(node, ast.Name) or get_name(node.value) in ("self", "cls")
            names.update([get_name(node).split(".")[-1]] if is_own else [])
    return {name for name in names if name.startswith("_")}


def check_private_use(source: Source) -> Places:
    """
    Find private names of an object that are used from outside.
    """
    for node in source.find(ast.Attribute):
        is_private = node.attr.startswith("_") and not node.attr.endswith("__") and node.attr not in TUPLE_NAMES
        is_inside = get_name(node.value) in ("self", "cls", "other") or ast.unparse(node.value) == "super()"
        if is_private and not is_inside and node.attr not in list_private_names(source.find_class(node)):
            yield node.lineno, f"{node.attr} belongs to its class alone"


def check_super(source: Source) -> Places:
    """
    Find an __init__ that forgets the class it comes from.
    """
    for owner in filter(get_bases, source.find(ast.ClassDef)):
        for method in list_methods(owner):
            if method.name == "__init__" and "super().__init__(" not in ast.unparse(method):
                yield method.lineno, "__init__ without super().__init__()"


def check_shared_values(source: Source) -> Places:
    """
    Find lists that all objects of a class would share.
    """
    for node in source.find(ast.Assign, ast.AnnAssign):
        target = node.targets[0] if isinstance(node, ast.Assign) else node.target
        is_shared = isinstance(node.value, COLLECTIONS) or is_empty_collection(node.value)
        if isinstance(source.parents[node], ast.ClassDef) and is_shared and not UPPER_CASE.fullmatch(get_name(target)):
            yield node.lineno, "all objects would share this value, make it in __init__ or with default_factory"


def check_caught_errors(source: Source) -> Places:
    """
    Find an except that catches everything.
    """
    for handler in source.find(ast.ExceptHandler):
        kinds = handler.type.elts if isinstance(handler.type, ast.Tuple) else [handler.type]
        if any(kind is None or get_name(kind) in ("Exception", "BaseException") for kind in kinds):
            yield handler.lineno, "except catches every error, name the one that you expect"


def check_silent_errors(source: Source) -> Places:
    """
    Find an except that does nothing and does not say why.
    """
    for handler in source.find(ast.ExceptHandler):
        rows = range(handler.lineno, handler.end_lineno + 1)
        is_silent = ast.unparse(handler.body[0]) in ("pass", "...", "continue")
        if is_silent and not any(row in source.comments for row in rows):
            yield handler.lineno, "the error is ignored without a comment that says why"


def check_raised_errors(source: Source) -> Places:
    """
    Check that an error has its own kind and a text.
    """
    for node in source.find(ast.Raise):
        call = node.exc
        name = get_name(call.func if isinstance(call, ast.Call) else call).split(".")[-1]
        has_text = isinstance(call, ast.Call) and (call.args or call.keywords)
        if name in ("Exception", "BaseException"):
            yield node.lineno, f"{name} says nothing, raise a kind of error that fits"
        elif name[:1].isupper() and name != "StopIteration" and not has_text:
            yield node.lineno, f"{name} without a text"


def check_exits(source: Source) -> Places:
    """
    Find places that end the program outside of main.
    """
    for node in source.find(ast.Call, ast.Raise):
        name = get_called_name(node) if isinstance(node, ast.Call) else get_name(node.exc)
        if name in ("exit", "quit", "os._exit", "SystemExit"):
            yield node.lineno, f"{name} ends the program, write sys.exit in main"
        function = source.find_function(node)
        if name == "sys.exit" and function is not None and function.name != "main":
            yield node.lineno, "only main ends the program, raise an error here"


def is_own_open(source: Source) -> bool:
    """
    Tell whether a class of the project has its own method open, for example a door.
    """
    trees = [source.tree] + [read_tree(get_module_path(source=source, module=module)) for module in source.modules]
    classes: list[ast.ClassDef] = []
    for tree in trees:
        classes += [node for node in tree.body if isinstance(node, ast.ClassDef)]
    return any("open" in [method.name for method in list_methods(owner)] for owner in classes)


def get_module_path(source: Source, module: str) -> str:
    """
    Get the path of a module of the project.
    """
    path = os.path.join(source.root, source.project, *module.split("."))
    package = os.path.join(path, "__init__.py")

    # a program may write its files into a folder with its own name, which is no package
    return package if os.path.isfile(package) else path + ".py"


def find_opened_files(source: Source) -> list[ast.Call]:
    """
    Find the calls that open a file.
    """
    calls: list[ast.Call] = []
    is_own = is_own_open(source)
    for node in source.find(ast.Call):
        is_method = isinstance(node.func, ast.Attribute) and node.func.attr == "open" and not is_own
        if get_name(node.func) == "open" or (is_method and get_name(node.func.value) not in source.imported_names):
            calls.append(node)
    return calls


def check_encoding(source: Source) -> Places:
    """
    Check that text files are read and written as UTF-8.
    """
    opened = find_opened_files(source)
    for node in source.find(ast.Call):
        is_text = isinstance(node.func, ast.Attribute) and node.func.attr in ("read_text", "write_text")
        if node not in opened and not is_text:
            continue
        keywords = {word.arg: ast.unparse(word.value) for word in node.keywords}
        modes = [] if is_text else [ast.unparse(value) for value in node.args] + [keywords.get("mode", "")]
        if not any(re.fullmatch(r"'[rwaxt+]*b[rwaxt+]*'", mode) for mode in modes) and "encoding" not in keywords:
            yield node.lineno, 'text file without encoding="utf-8"'


def check_closed_files(source: Source) -> Places:
    """
    Check that with closes every file.
    """
    for node in find_opened_files(source):
        if not isinstance(source.parents[node], ast.withitem):
            yield node.lineno, "file that is not opened with with"


def check_asserts(source: Source) -> Places:
    """
    Find assert in a program, tests have a rule of their own.
    """
    for node in source.find(ast.Assert):
        if not source.is_test:
            yield node.lineno, "Python can leave out an assert, raise an error here"


def check_dangerous_calls(source: Source) -> Places:
    """
    Find calls that run a text as a program.
    """
    for node in source.find(ast.Call):
        name = get_name(node.func)
        if name in ("eval", "exec", "os.system", "os.popen", "pickle.load", "pickle.loads"):
            yield node.lineno, f"{name} can run what somebody else wrote"
        if any(word.arg == "shell" and not is_constant(word.value, type(None)) for word in node.keywords):
            yield node.lineno, "shell= can run what somebody else wrote"


def check_breakpoints(source: Source) -> Places:
    """
    Find what a search for a mistake has left.
    """
    for node in source.find(ast.Call):
        if get_name(node.func) in ("breakpoint", "pdb.set_trace"):
            yield node.lineno, "breakpoint in finished code"


def check_test_file(source: Source) -> Places:
    """
    Check that a test file belongs to a module and is run by python -m unittest.
    """
    if source.name.startswith("test_"):
        subjects = ".".join(source.modules).split(".")
        if source.name.removeprefix("test_") not in subjects:
            yield 1, f"there is no module {source.name.removeprefix('test_')} that it tests"
    for node in source.find(ast.Call):
        if get_name(node.func) == "unittest.main":
            yield node.lineno, "unittest.main(), the command is python -m unittest"


def check_test_classes(source: Source) -> Places:
    """
    Check that tests stand in a class that unittest finds.
    """
    for node in source.tree.body if source.name.startswith("test_") else ():
        if isinstance(node, ast.ClassDef) and node.name.startswith("Test") != is_test_case(node):
            yield node.lineno, "a class with tests is class TestName(unittest.TestCase)"
        elif isinstance(node, FUNCTIONS) and node.name.startswith("test"):
            yield node.lineno, "nobody runs a test outside of a class"


def check_test_names(source: Source) -> Places:
    """
    Find methods of a test class that nobody runs.
    """
    used = {node.attr for node in source.find(ast.Attribute)}
    for owner in filter(is_test_case, source.find(ast.ClassDef)):
        for method in list_methods(owner):
            if not method.name.startswith(("test_", "__")) and method.name not in FIXTURES and method.name not in used:
                yield method.lineno, f"nobody runs {method.name}, a test starts with test_"


def check_test_calls(source: Source) -> Places:
    """
    Check that a failed test can say what was wrong.
    """
    for node in source.find(ast.Assert):
        if source.is_test:
            yield node.lineno, "assert shows no values, use self.assertEqual"
    for node in source.find(ast.Call):
        if get_name(node.func) not in ("self.assertTrue", "self.assertFalse"):
            continue
        words = {word.arg: word.value for word in node.keywords}
        if node.args or set(words) != {"expr", "msg"}:
            yield node.lineno, "write expr= and msg=, a second value would only be the message"
        elif isinstance(words["expr"], ast.Compare):
            yield node.lineno, "assertEqual, assertIn or assertLess shows both values"


def check_empty_tests(source: Source) -> Places:
    """
    Find tests that check nothing.
    """
    for owner in filter(is_test_case, source.find(ast.ClassDef)):
        helpers = tuple(f"self.{method.name}" for method in list_methods(owner))
        for method in list_methods(owner):
            calls = [get_name(node.func) for node in ast.walk(method) if isinstance(node, ast.Call)]
            is_checked = any(name.split(".")[-1].startswith(("assert", "fail")) or name in helpers for name in calls)
            if method.name.startswith("test_") and not is_checked:
                yield method.lineno, f"{method.name} checks nothing"


def check_waiting(source: Source) -> Places:
    """
    Find tests that wait.
    """
    for node in source.find(ast.Call):
        if source.is_test and get_name(node.func) in ("time.sleep", "input"):
            yield node.lineno, f"the test waits at {get_name(node.func)}"


CHECKS = {
    "P-101": check_spaces,
    "P-102": check_blank_lines,
    "P-103": check_quotes,
    "P-104": check_line_length,
    "P-105": check_one_statement,
    "P-106": check_split_calls,
    "P-202": check_file_name,
    "P-203": check_module_docstring,
    "P-204": check_top_level,
    "P-205": check_guard,
    "P-206": check_first_line,
    "P-207": check_init,
    "P-301": check_import_form,
    "P-302": check_import_order,
    "P-303": check_import_origin,
    "P-304": check_unused_imports,
    "P-401": check_hints,
    "P-402": check_variable_hints,
    "P-403": check_docstrings,
    "P-404": check_docstring_form,
    "P-405": check_defaults,
    "P-406": check_keywords,
    "P-407": check_early_leaving,
    "P-408": check_returns,
    "P-409": check_globals,
    "P-410": check_double_names,
    "P-501": check_comment_form,
    "P-502": check_comment_place,
    "P-503": check_block_comments,
    "P-504": check_comment_words,
    "P-505": check_trailing_comments,
    "P-601": check_name_case,
    "P-602": check_words,
    "P-603": check_hidden_names,
    "P-604": check_constants,
    "P-605": check_private_names,
    "P-606": check_questions,
    "P-701": check_text_values,
    "P-702": check_comparisons,
    "P-703": check_choices,
    "P-704": check_emptiness,
    "P-706": check_nesting,
    "P-707": check_lambdas,
    "P-708": check_indexes,
    "P-709": check_changes_in_loops,
    "P-710": check_repeated_lists,
    "P-801": check_attributes,
    "P-802": check_private_use,
    "P-803": check_super,
    "P-804": check_shared_values,
    "P-901": check_caught_errors,
    "P-902": check_silent_errors,
    "P-903": check_raised_errors,
    "P-904": check_exits,
    "P-905": check_encoding,
    "P-906": check_closed_files,
    "P-907": check_asserts,
    "P-908": check_dangerous_calls,
    "P-909": check_breakpoints,
    "T-101": check_test_file,
    "T-102": check_test_classes,
    "T-103": check_test_names,
    "T-104": check_test_calls,
    "T-105": check_empty_tests,
    "T-106": check_waiting,
}

# rules about whole folders and what --fix can repair
FOLDER_RULES = ("P-201", "P-207", "P-208")
FORMATTERS = {
    "P-102": format_python.format_blank_lines,
    "P-101": format_python.format_spaces,
    "P-103": format_python.format_quotes,
}

RULES = tuple(sorted(set(CHECKS) | set(FOLDER_RULES)))


def fix(root: str, path: str, rules: list[str]) -> None:
    """
    Repair the layout of a file, as far as the rules allow it.
    """
    full_path = os.path.join(root, path)
    with open(full_path, "rb") as file:
        data = file.read()

    # a file that Python cannot read stays as it is
    old_text = data.decode("utf-8", "replace")
    text = old_text
    if old_text.encode("utf-8") != data or not format_python.is_same_program(first=text, second=text):
        return
    for rule, formatter in FORMATTERS.items():
        if rule in rules and text.strip():
            text = formatter(text)
    if text != old_text:
        with open(full_path, "w", encoding="utf-8", newline="") as file:
            file.write(text)


def check(root: str, path: str) -> list[Finding]:
    """
    Check one file against every rule.
    """
    try:
        source = Source(root=root, path=path)
    except (SyntaxError, UnicodeDecodeError) as error:
        row = getattr(error, "lineno", None) or 1
        return [Finding(path=path, row=row, rule="S-002", message=f"Python cannot read the file: {error}")]
    findings: list[Finding] = []
    for rule, check_rule in CHECKS.items():
        findings += [Finding(path=path, row=row, rule=rule, message=message) for row, message in check_rule(source)]
    return findings


def check_projects(root: str, folders: tuple[str, ...]) -> list[Finding]:
    """
    Check the folders of the projects.
    """
    findings: list[Finding] = []
    for folder in folders:
        base = os.path.join(root, folder)
        for name in sorted(os.listdir(base)) if os.path.isdir(base) else ():
            path = f"{folder}/{name}"
            if name == "README.md":
                continue
            if not os.path.isdir(os.path.join(base, name)):
                findings.append(Finding(path=path, row=0, rule="P-201", message="file outside of a project"))
                continue
            if not re.fullmatch(r"[a-z][a-z0-9_]*", name):
                findings.append(Finding(path=path, row=0, rule="P-201", message="folder name is not in lower case"))
            modules = list_modules(root=root, project=path)

            # a project can begin with its plan, before the first line of code
            if not modules and not os.path.isfile(os.path.join(base, name, "PLAN.txt")):
                findings.append(Finding(path=path, row=0, rule="P-201", message="project without a Python file"))

            # python -m unittest and import find only what stands in a package
            packages = {module.rpartition(".")[0] for module in modules} - {""}
            for package in sorted(packages - set(modules)):
                message = f"the folder {package} has no __init__.py"
                findings.append(Finding(path=path, row=0, rule="P-207", message=message))
    return findings


def check_exercises(root: str) -> list[Finding]:
    """
    Check that every exercise has a solution with the same Python files, so that its tests are the ones we have run.
    """
    findings: list[Finding] = []
    base = os.path.join(root, "exercises")
    for folder, folders, names in os.walk(base):
        folders[:] = sorted(name for name in folders if name != "__pycache__")
        for name in sorted(names):
            place = os.path.relpath(os.path.join(folder, name), base)
            solution = os.path.join(root, "solutions", place)
            if not name.endswith(".py"):
                continue
            if not os.path.isfile(solution) or not filecmp.cmp(os.path.join(folder, name), solution, shallow=False):
                path = f"exercises/{place.replace(os.sep, '/')}"
                findings.append(Finding(path=path, row=0, rule="P-208", message="solutions/ has not the same file"))
    return findings
