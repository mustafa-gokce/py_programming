"""
Read a Python file and its project, for all modules with rules.
"""

import ast
import collections.abc
import dataclasses
import functools
import itertools
import os
import re
import sys
import warnings

import format_python
import style_tree

# names that a class of the standard library asks for
FOREIGN_NAMES = re.compile(
    r"(setUp|tearDown)(Class|Module)?|asyncSetUp|asyncTearDown|maxDiff|do_[A-Z]+"
)

# what a check gives: the row and the message of every finding
Places = collections.abc.Iterator[tuple[int, str]]


@dataclasses.dataclass(order=True, frozen=True)
class Finding:
    """
    One place that breaks a rule.
    """

    path: str  # file or folder, from the root of the repository
    row: int  # row in the file, 0 for a folder
    rule: str  # number of the rule
    message: str  # what is wrong


@dataclasses.dataclass(frozen=True, eq=False)
class Source:
    """
    One Python file with its lines, its comments and its tree.
    """

    root: str  # folder of the repository
    path: str  # path of the file from the root
    project: str  # folder of the program, from the root
    original_text: str  # content with the line ends of the file
    text: str  # content with LF at the line ends
    lines: list[str]  # rows count from 1, this list from 0
    tree: ast.Module  # the program as Python reads it
    nodes: list[ast.AST]  # every node of the tree
    parents: dict[ast.AST, ast.AST]  # the node around each node
    comments: dict[int, str]  # text of the comment in each row that has one
    inner_rows: set[int]  # rows that go on from the row above

    @property
    def name(self) -> str:
        """
        Get the name of the module.
        """
        return os.path.basename(self.path).removesuffix(".py")

    @property
    def in_tests(self) -> bool:
        """
        Get whether the file belongs to the tests, some rules differ there.
        """
        return _is_test_path(self.path)

    @property
    def modules(self) -> list[str]:
        """
        Get the modules of the project with their packages.
        """
        return list_modules(root=self.root, project=self.project)

    @property
    def module(self) -> str:
        """
        Get the name of the module with its packages, for example shelf.book.
        """
        path = self.path.removeprefix(f"{self.project}/").removesuffix(".py")

        # expose the name with points, a package is called like its folder
        return path.replace("/", ".").removesuffix(".__init__")

    def find(self, *kinds: type) -> list:
        """
        Find all nodes of some kinds.
        """
        return [node for node in self.nodes if isinstance(node, kinds)]

    def get_owner(self, node: ast.AST, *kinds: type) -> ast.AST | None:
        """
        Get the nearest node of some kinds around a node, None when there is none.
        """
        owner = self.parents.get(node)
        while owner is not None and not isinstance(owner, kinds):
            owner = self.parents.get(owner)

        # expose the owner
        return owner

    def get_function(self, node: ast.AST) -> ast.AST | None:
        """
        Get the function around a node, None outside of all functions.
        """
        return self.get_owner(node, *style_tree.FUNCTIONS)

    def get_class(self, node: ast.AST) -> ast.ClassDef | None:
        """
        Get the class around a node, None outside of all classes.
        """
        return self.get_owner(node, ast.ClassDef)

    def get_line(self, row: int) -> str:
        """
        Get a line by its row, an empty text outside of the file.
        """
        return self.lines[row - 1] if 1 <= row <= len(self.lines) else ""

    def is_alone(self, row: int) -> bool:
        """
        Get whether a line holds only a comment.
        """
        return row in self.comments and self.get_line(row).lstrip().startswith("#")

    def list_imported_names(self) -> set[str]:
        """
        List the names that the imports of the file make, only their first part.
        """
        names: set[str] = set()
        for node in self.find(*style_tree.IMPORTS):
            names.update(part.asname or part.name.split(".")[0] for part in node.names)

        # expose the names
        return names


def read_source(root: str, path: str, project: str) -> Source:
    """
    Read one file of the repository.
    """
    with open(os.path.join(root, path), encoding="utf-8", newline="") as file:
        original_text = file.read()

    # read the program without the warnings of Python
    text = original_text.replace("\r\n", "\n")
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        tree = ast.parse(text)

    # connect every node with the node around it
    nodes = style_tree.list_nodes(tree)
    parents: dict[ast.AST, ast.AST] = {}
    for node in nodes:
        parents.update(dict.fromkeys(ast.iter_child_nodes(node), node))

    # find the comments
    tokens = format_python.read_tokens(text)
    comments = {part.first_row: part.text for part in tokens if part.kind == "COMMENT"}

    # expose the file
    return Source(
        root=root,
        path=path,
        project=project,
        original_text=original_text,
        text=text,
        lines=text.split("\n"),
        tree=tree,
        nodes=nodes,
        parents=parents,
        comments=comments,
        inner_rows=_list_inner_rows(tokens),
    )


def _list_inner_rows(tokens: list[format_python.Token]) -> set[int]:
    """
    List the rows inside brackets and inside texts of several lines.
    """
    rows: set[int] = set()
    depth = 0
    first_row = 0
    for token in tokens:
        if token.kind == "STRING":
            rows.update(range(token.first_row + 1, token.last_row + 1))
        elif token.text in format_python.OPENING_BRACKETS:
            first_row = token.first_row if depth == 0 else first_row
            depth += 1
        elif token.text in format_python.CLOSING_BRACKETS:
            depth -= 1
            rows.update(range(first_row + 1, token.last_row + 1) if depth == 0 else ())

    # expose the rows
    return rows


def _is_test_path(path: str) -> bool:
    """
    Get whether a file belongs to the tests.
    """
    *folders, name = path.split("/")

    # expose the answer
    return name.startswith("test_") or "tests" in folders


def get_project(path: str) -> str:
    """
    Get the folder of the project that a file belongs to.
    """
    folder, _, rest = path.partition("/")
    name, separator, _ = rest.partition("/")

    # expose the folder, the files of tools/ are one project
    return f"{folder}/{name}" if separator else folder


@functools.cache
def list_modules(root: str, project: str) -> list[str]:
    """
    List the modules of a project with their packages, for example shelf.book.
    """
    modules: list[str] = []
    base = os.path.join(root, project)
    for folder, folders, names in os.walk(base):
        folders[:] = sorted(name for name in folders if name != "__pycache__")
        package = os.path.relpath(folder, base).replace(os.sep, ".").strip(".")
        for name in sorted(name for name in names if name.endswith(".py")):
            module = "" if name == "__init__.py" else name.removesuffix(".py")
            modules.append(".".join(part for part in (package, module) if part))

    # expose the modules, one of a package has a dot in its name
    return modules


def _get_module_path(source: Source, module: str) -> str:
    """
    Get the path of a module of the project.
    """
    path = os.path.join(source.root, source.project, *module.split("."))
    package = os.path.join(path, "__init__.py")

    # expose the package, but a program may write files into a folder with its name
    return package if os.path.isfile(package) else path + ".py"


@functools.cache
def read_tree(path: str) -> ast.Module:
    """
    Read the tree of another file of the project, an empty one for a broken file.
    """
    try:
        return _parse_file(path)
    except (SyntaxError, UnicodeDecodeError):
        return ast.Module(body=[], type_ignores=[])


def _parse_file(path: str) -> ast.Module:
    """
    Parse a file without the warnings of Python.
    """
    with open(path, encoding="utf-8") as file:
        text = file.read()

    # expose the tree
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        return ast.parse(text)


def read_modules(source: Source, with_tests: bool) -> list[tuple[str, ast.Module]]:
    """
    Read all modules of the project, each one as its name and its tree.
    """
    modules: list[tuple[str, ast.Module]] = []
    for module in source.modules:
        path = _get_module_path(source=source, module=module)
        relative = os.path.relpath(path, source.root).replace(os.sep, "/")
        if with_tests or not _is_test_path(relative):
            modules.append((module, read_tree(path)))

    # expose the modules in the order of their names
    return modules


def _is_started(tree: ast.Module) -> bool:
    """
    Get whether a file does something by itself, a finished program has its guard.
    """
    called_parts = [part for part in tree.body if isinstance(part, ast.Expr)]
    called_parts = [part for part in called_parts if isinstance(part.value, ast.Call)]

    # expose the answer
    return bool(called_parts) or any(style_tree.is_guard(part) for part in tree.body)


def _get_origin(source: Source, node: ast.ImportFrom) -> str:
    """
    Get the module of the project from which an import takes its names.
    """
    fitting = [name for name in source.modules if name.endswith(node.module or "")]

    # expose the last one, a module of a package has the longest name
    return fitting[-1] if fitting else ""


def _list_uses(source: Source, module: str, node: ast.stmt) -> set[tuple[str, str]]:
    """
    List what a statement of a module uses, as pairs of a module and a name.
    """
    uses = {(module, name) for name in style_tree.list_loaded(node)}
    for part in ast.walk(node):
        # plan.create_plan belongs to the module plan
        owner, _, name = style_tree.get_name(part).rpartition(".")
        uses.add((owner, name))

        # from plan import create_plan is the same use
        if isinstance(part, ast.ImportFrom):
            origin = _get_origin(source=source, node=part)
            uses.update((origin, alias.name) for alias in part.names)

    # expose the pairs
    return uses


def _get_constant_name(node: ast.stmt) -> str:
    """
    Get the name of the constant that a statement makes, or an empty text.
    """
    made = isinstance(node, (ast.Assign, ast.AnnAssign))
    name = style_tree.get_target_name(node) if made else ""

    # expose the name, every other statement runs with the program
    return name if style_tree.UPPER_CASE.fullmatch(name) else ""


def _read_uses(source: Source) -> dict[tuple[str, str], set[tuple[str, str]]]:
    """
    Read what each name of the project uses, all names as pairs with their module.
    An empty name stands for the lines that make no name, such as the guard.
    """
    uses: dict[tuple[str, str], set[tuple[str, str]]] = {}
    for module, tree in read_modules(source=source, with_tests=True):
        for node in tree.body:
            defined = isinstance(node, style_tree.DEFINITIONS)
            name = node.name if defined else _get_constant_name(node)
            found = _list_uses(source=source, module=module, node=node)
            uses.setdefault((module, name), set()).update(found)

    # expose the table
    return uses


def list_unstarted(source: Source) -> set[str]:
    """
    List the modules that no program uses yet, somebody still works on them.
    """
    modules = read_modules(source=source, with_tests=False)
    imported_modules: set[str] = set()
    for _, tree in modules:
        imports = [node for node in tree.body if isinstance(node, style_tree.IMPORTS)]
        for node in imports:
            imported_modules.update(style_tree.list_imported(node))

    # expose the modules that nobody imports and that are no programs
    return {name for name, tree in modules if not _is_started(tree)} - imported_modules


def list_used_names(source: Source) -> set[str]:
    """
    List the names of a file that its project uses, also in a test.
    A use inside something that is unused itself does not count.
    """
    uses = _read_uses(source)
    unstarted = list_unstarted(source)

    # begin with what runs by itself, then follow every use
    waiting_names = [
        (module, name)
        for module, name in uses
        if module in unstarted or name in ("", "main") or name.startswith("Test")
    ]
    reached_names = set(waiting_names)
    while waiting_names:
        more_names = uses.get(waiting_names.pop(), set()) - reached_names
        reached_names |= more_names
        waiting_names += more_names

    # expose the names of this file
    return {name for module, name in reached_names if module == source.module}


def list_foreign_names(source: Source) -> set[str]:
    """
    List the names that the other files of the project take from a file.
    """
    names: set[str] = set()
    for (module, _), uses in _read_uses(source).items():
        if module != source.module:
            names.update(name for owner, name in uses if owner == source.module)

    # expose the names
    return names


def read_imported(source: Source) -> list[tuple[str, ast.Module]]:
    """
    Read the modules that a file can use: itself without a prefix, the others with one.
    """
    modules = [("", source.tree)]
    imports = [style_tree.list_imported(node) for node in source.find(ast.Import)]
    names = set(itertools.chain.from_iterable(imports)) & set(source.modules)
    for name in sorted(names):
        path = _get_module_path(source=source, module=name)
        modules.append((f"{name}.", read_tree(path)))

    # expose each prefix with its tree
    return modules


def is_own_module(source: Source, name: str) -> bool:
    """
    Get whether a name belongs to a module of the project and not to Python.
    """
    first = name.split(".")[0]
    own = [""] + [module.split(".")[0] for module in source.modules]

    # expose the answer, a loose file does not have its modules beside it
    return first in own or first not in sys.stdlib_module_names


def list_new_names(source: Source) -> list[tuple[int, str, ast.AST]]:
    """
    List the names that a file makes: row, name and node.
    Names that Python itself asks for are left out.
    """
    names: list[tuple[int, str, ast.AST]] = []
    for node in source.nodes:
        name = ""
        if isinstance(node, style_tree.DEFINITIONS):
            name = node.name
        elif isinstance(node, ast.arg):
            name = node.arg
        elif isinstance(node, (ast.Name, ast.Attribute)):
            stored = isinstance(node.ctx, ast.Store)
            name = getattr(node, "attr", getattr(node, "id", "")) if stored else ""
        elif isinstance(node, ast.ExceptHandler):
            name = node.name or ""

        # leave out what Python prescribes
        foreign = style_tree.SPECIAL_NAME.fullmatch(name) or FOREIGN_NAMES.fullmatch(name)
        if name and not foreign:
            names.append((node.lineno, name, node))

    # expose the names
    return names


def list_scopes(source: Source) -> list[tuple[ast.AST, list[ast.Name]]]:
    """
    List the file and its functions, each with the variables that get a value there.
    """
    names = [node for node in source.find(ast.Name) if isinstance(node.ctx, ast.Store)]
    names = [node for node in names if not _is_field(source=source, node=node)]
    owned_names: dict[ast.AST, list[ast.Name]] = {}
    for node in sorted(names, key=style_tree.get_row):
        scope = source.get_function(node) or source.tree
        owned_names.setdefault(scope, []).append(node)

    # find every scope, also one without variables
    scopes = source.find(ast.Module, *style_tree.FUNCTIONS)

    # expose each one with its variables
    return [(scope, owned_names.get(scope, [])) for scope in scopes]


def _is_field(source: Source, node: ast.AST) -> bool:
    """
    Get whether a variable stands directly in a class.
    """
    owner = source.parents.get(node)
    while isinstance(owner, (ast.expr, ast.Assign, ast.AnnAssign)):
        owner = source.parents.get(owner)

    # expose the answer
    return isinstance(owner, ast.ClassDef)
