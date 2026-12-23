"""
Ask the syntax tree of a Python file, for all modules with rules.
"""

import ast
import functools
import re

import format_python

FUNCTIONS = (ast.FunctionDef, ast.AsyncFunctionDef)  # both forms of def
DEFINITIONS = FUNCTIONS + (ast.ClassDef,)  # what can have a docstring
IMPORTS = (ast.Import, ast.ImportFrom)  # both forms of import
LEAVING = (ast.Return, ast.Raise, ast.Continue, ast.Break)  # nothing runs after them

# displays and comprehensions whose value can be changed
COLLECTIONS = (
    ast.List,
    ast.Dict,
    ast.Set,
    ast.ListComp,
    ast.DictComp,
    ast.SetComp,
)

SNAKE_CASE = re.compile(r"_?[a-z][a-z0-9_]*|_")  # functions and variables
PASCAL_CASE = re.compile(r"_?[A-Z][A-Za-z0-9]*")  # classes
UPPER_CASE = re.compile(r"_?[A-Z][A-Z0-9_]*")  # constants
SPECIAL_NAME = re.compile(r"__\w+__")  # names that Python itself uses

# methods that change a list, a dictionary or a set
CHANGING_METHODS = (
    "add",
    "append",
    "clear",
    "discard",
    "extend",
    "insert",
    "pop",
    "popitem",
    "remove",
    "reverse",
    "setdefault",
    "sort",
    "update",
)

# calls that only build a value from the values in their brackets
VALUE_CALLS = (
    "datetime.date",
    "datetime.date.fromisoformat",
    "datetime.datetime",
    "datetime.time",
    "datetime.timedelta",
    "frozenset",
    "pathlib.Path",
    "set",
    "tuple",
)

# calls that build an empty collection, the last three are from the module collections
EMPTY_CALLS = ("list", "dict", "set", "deque", "Counter", "defaultdict")

# functions that work on a list without another name for it
SHUFFLING_CALLS = ("random.shuffle", "heapq.heapify")


@functools.cache
def list_nodes(tree: ast.Module) -> list[ast.AST]:
    """
    List every node of a file, many rules ask for the same one.
    """
    return list(ast.walk(tree))


def get_name(node: ast.AST | None) -> str:
    """
    Get the name of a function or a variable with its points, or an empty text.
    """
    if isinstance(node, ast.Name):
        return node.id

    # the owner of an attribute must have a name too
    if isinstance(node, ast.Attribute) and get_name(node.value):
        return f"{get_name(node.value)}.{node.attr}"

    # expose an empty text, nothing else has a name
    return ""


def get_called_name(node: ast.AST | None) -> str:
    """
    Get the name of the function that a call uses, or an empty text.
    """
    return get_name(node.func) if isinstance(node, ast.Call) else ""


def get_row(node: ast.AST) -> int:
    """
    Get the row of a node.
    """
    return node.lineno


def list_targets(node: ast.AST) -> list[ast.expr]:
    """
    List what gets a value from a statement.
    """
    if isinstance(node, ast.Assign):
        return node.targets

    # every other statement has one target at most
    target = getattr(node, "target", None)

    # expose it
    return [target] if target is not None else []


def get_target_name(node: ast.AST) -> str:
    """
    Get the name of the first thing that gets a value from a statement.
    """
    return next((get_name(target) for target in list_targets(node)), "")


def is_guard(statement: ast.AST) -> bool:
    """
    Get whether a statement is if __name__ == "__main__".
    """
    if not isinstance(statement, ast.If):
        return False

    # expose the comparison, the quotes play no part
    return ast.unparse(statement.test) == "__name__ == '__main__'"


def is_constant(node: ast.AST | None, *kinds: type) -> bool:
    """
    Get whether a node is a written value of some kinds, True is no number.
    """
    return isinstance(node, ast.Constant) and type(node.value) in kinds


def is_empty_collection(node: ast.AST | None) -> bool:
    """
    Get whether a value is a new empty collection, also one of the module collections.
    """
    if isinstance(node, (ast.List, ast.Dict)):
        return ast.unparse(node) in ("[]", "{}")

    # only a call without values is left
    if not isinstance(node, ast.Call) or node.keywords:
        return False

    # a defaultdict has one value for its missing keys
    name = get_name(node.func).removeprefix("collections.")
    limit = 1 if name == "defaultdict" else 0

    # expose the answer
    return name in EMPTY_CALLS and len(node.args) <= limit


def is_literal(node: ast.AST | None) -> bool:
    """
    Get whether a value is complete in the code: a number, a text, a filled collection.
    """
    if is_constant(node, int, float, str):
        return True

    # find the parts of every other value
    parts: list[ast.expr | None] = []
    if isinstance(node, ast.UnaryOp):
        parts = [node.operand]
    elif isinstance(node, ast.BinOp):
        parts = [node.left, node.right]
    elif isinstance(node, (ast.List, ast.Tuple, ast.Set)):
        parts = node.elts
    elif isinstance(node, ast.Dict):
        parts = node.keys + node.values
    elif get_called_name(node) in VALUE_CALLS:
        parts = node.args + [word.value for word in node.keywords]

    # expose the answer, all parts must be complete too
    return bool(parts) and all(is_literal(part) for part in parts)


def is_test_case(node: ast.AST | None) -> bool:
    """
    Get whether a class holds tests.
    """
    if not isinstance(node, ast.ClassDef):
        return False

    # expose the answer of its bases
    return any(get_name(base).endswith("TestCase") for base in node.bases)


def get_bases(node: ast.ClassDef) -> list[str]:
    """
    Get the names of the classes that a class is made from, without TestCase.
    """
    names = [ast.unparse(base) for base in node.bases]

    # expose the bases that say something
    return [name for name in names if name != "object" and "TestCase" not in name]


def list_methods(node: ast.ClassDef) -> list[ast.AST]:
    """
    List the methods of a class.
    """
    return [part for part in node.body if isinstance(part, FUNCTIONS)]


def list_parameters(function: ast.AST) -> list[ast.arg]:
    """
    List all parameters of a function.
    """
    arguments = function.args
    others = [part for part in (arguments.vararg, arguments.kwarg) if part is not None]

    # expose them in the order of the head
    return arguments.posonlyargs + arguments.args + arguments.kwonlyargs + others


def list_decorators(node: ast.AST) -> list[str]:
    """
    List the names of the decorators of a function or a class.
    """
    decorators = getattr(node, "decorator_list", [])
    parts = [part.func if isinstance(part, ast.Call) else part for part in decorators]

    # expose their names
    return [get_name(part) for part in parts]


def is_setter(node: ast.AST) -> bool:
    """
    Get whether a method sets or deletes a property.
    """
    return any(name.endswith((".setter", ".deleter")) for name in list_decorators(node))


def get_docstring(node: ast.AST) -> ast.stmt | None:
    """
    Get the docstring of a module, a class or a function, or None without one.
    """
    if not node.body or not format_python.is_docstring(node.body[0]):
        return None

    # expose the statement
    return node.body[0]


def list_code(node: ast.AST) -> list[ast.stmt]:
    """
    List the statements of a function or a class without its docstring.
    """
    return node.body if get_docstring(node) is None else node.body[1:]


def list_suites(node: ast.AST) -> list[list[ast.stmt]]:
    """
    List the blocks of statements that belong directly to a statement.
    """
    suites = [getattr(node, name, []) for name in ("body", "orelse", "finalbody")]

    # expose the lists, the body of a lambda is no list
    return [suite for suite in suites if isinstance(suite, list) and suite]


def is_leaving(block: list[ast.stmt]) -> bool:
    """
    Get whether the program never comes to the line after a block of a function.
    """
    last = block[-1] if block else None
    if isinstance(last, ast.If):
        leaving = is_leaving(last.body) and is_leaving(last.orelse)
    elif isinstance(last, ast.With):
        leaving = is_leaving(last.body)
    elif isinstance(last, ast.Try):
        blocks = [last.orelse or last.body]
        blocks += [handler.body for handler in last.handlers]
        leaving = is_leaving(last.finalbody) or all(is_leaving(part) for part in blocks)
    elif isinstance(last, ast.Match):
        leaving = _is_leaving_match(last)
    elif isinstance(last, (ast.For, ast.While)):
        leaving = _is_leaving_loop(last)
    else:
        leaving = isinstance(last, (ast.Return, ast.Raise))

    # expose the answer of the last statement
    return leaving


def _is_leaving_match(node: ast.Match) -> bool:
    """
    Get whether a match has a case for the rest and leaves in every case.
    """
    pattern = node.cases[-1].pattern

    # case _ takes everything that is left
    rest = isinstance(pattern, ast.MatchAs) and pattern.pattern is None

    # expose the answer of all cases
    return rest and all(is_leaving(case.body) for case in node.cases)


def _is_leaving_loop(node: ast.For | ast.While) -> bool:
    """
    Get whether a loop has no break and never ends, or leaves in its else.
    """
    if any(isinstance(part, ast.Break) for part in ast.walk(node)):
        return False

    # while True has no other end
    endless = isinstance(node, ast.While) and is_constant(node.test, bool)

    # expose the answer
    return endless or is_leaving(node.orelse)


def is_hint(node: ast.AST | None) -> bool:
    """
    Get whether a statement gives a name to a type.
    """
    if isinstance(node, ast.TypeAlias):
        return True

    # every other type is the value of an assignment
    if not isinstance(node, ast.Assign):
        return False

    # a named tuple is a type as well
    named = get_called_name(node.value) == "collections.namedtuple"
    union = isinstance(node.value, ast.BinOp) and isinstance(node.value.op, ast.BitOr)

    # expose the answer
    return named or union or isinstance(node.value, ast.Subscript)


def list_imported(node: ast.Import | ast.ImportFrom) -> list[str]:
    """
    List the modules that an import names, a point stands for the own package.
    """
    if isinstance(node, ast.Import):
        return [name.name for name in node.names]

    # expose the only module of from ... import
    return ["." if node.level > 0 else node.module]


def list_loaded(node: ast.AST) -> set[str]:
    """
    List the names whose values a part of a program uses.
    """
    names = [part for part in ast.walk(node) if isinstance(part, ast.Name)]

    # expose the names that are read
    return {part.id for part in names if not isinstance(part.ctx, ast.Store)}


def list_changed_names(node: ast.AST) -> set[str]:
    """
    List the names whose content a part of a program changes, as in names.append(name).
    """
    names: set[str] = set()
    for part in ast.walk(node):
        if isinstance(part, ast.Subscript) and not isinstance(part.ctx, ast.Load):
            names.add(get_name(part.value))
        elif isinstance(part, ast.Call) and get_name(part.func) in SHUFFLING_CALLS:
            names.update(get_name(value) for value in part.args)
        elif isinstance(part, ast.Call) and isinstance(part.func, ast.Attribute):
            changed = part.func.attr in CHANGING_METHODS
            names.update([get_name(part.func.value)] if changed else [])

    # expose the names, also those with points
    return names - {""}
