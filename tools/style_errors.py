"""
Check errors, files and output: the rules P-9.
"""

import ast
import re

import style_source
import style_tree

# calls that run a text as a program
DANGEROUS_CALLS = (
    "eval",
    "exec",
    "os.popen",
    "os.system",
    "pickle.load",
    "pickle.loads",
)

ENDING_CALLS = ("exit", "quit", "os._exit", "SystemExit")  # main has sys.exit for this

REFUSING_CALLS = ("parser.error", "sys.exit")  # they show a message and stop

SERVER_NAME = re.compile(r"(\w+\.)*\w+Server")  # a class whose objects keep a port open

BINARY_MODE = re.compile(r"'[rwaxt+]*b[rwaxt+]*'")  # for a file without an encoding


def check_caught_errors(source: style_source.Source) -> style_source.Places:
    """
    Find an except that catches everything.
    """
    for handler in source.find(ast.ExceptHandler):
        grouped = isinstance(handler.type, ast.Tuple)
        kinds = handler.type.elts if grouped else [handler.type]
        names = {style_tree.get_name(kind) for kind in kinds}
        if not names.isdisjoint(("", "Exception", "BaseException")):
            yield handler.lineno, "except catches every error, name the one you expect"


def check_silent_errors(source: style_source.Source) -> style_source.Places:
    """
    Find an except that does nothing, or goes on without saying why.
    """
    for handler in source.find(ast.ExceptHandler):
        rows = range(handler.lineno, handler.end_lineno + 1)
        step = ast.unparse(handler.body[0])
        if step in ("pass", "..."):
            yield handler.lineno, "empty except, the error disappears without a word"
        elif step == "continue" and not any(row in source.comments for row in rows):
            yield handler.lineno, "the error is ignored without a comment that says why"


def check_raised_errors(source: style_source.Source) -> style_source.Places:
    """
    Check that an error has its own kind, and a text that is built before.
    """
    for node in source.find(ast.Raise):
        called = isinstance(node.exc, ast.Call)
        name = style_tree.get_name(node.exc.func if called else node.exc).split(".")[-1]
        described = called and (node.exc.args or node.exc.keywords)
        if name in ("Exception", "BaseException"):
            yield node.lineno, f"{name} says nothing, raise a kind of error that fits"
        elif name[:1].isupper() and name != "StopIteration" and not described:
            yield node.lineno, f"{name} without a text"

    # a refusal with values gets a name first
    refusals = [node.exc for node in source.find(ast.Raise)]
    refusals += _find_refusals(source)
    for call in refusals:
        texts = call.args if isinstance(call, ast.Call) else []
        if any(isinstance(text, (ast.JoinedStr, ast.BinOp)) for text in texts):
            yield call.lineno, "build the text first: warning_message = ..."


def _find_refusals(source: style_source.Source) -> list[ast.Call]:
    """
    Find the calls that stop the program with a message.
    """
    calls = source.find(ast.Call)

    # expose the calls
    return [call for call in calls if style_tree.get_name(call.func) in REFUSING_CALLS]


def check_exits(source: style_source.Source) -> style_source.Places:
    """
    Find places that end the program outside of main.
    """
    for node in source.find(ast.Call, ast.Raise):
        called = isinstance(node, ast.Call)
        name = style_tree.get_name(node.func if called else node.exc)
        if name in ENDING_CALLS:
            yield node.lineno, f"{name} ends the program, write sys.exit in main"
        function = source.get_function(node)
        if name == "sys.exit" and function is not None and function.name != "main":
            yield node.lineno, "only main ends the program, raise an error here"


def _find_opened_files(source: style_source.Source) -> list[ast.Call]:
    """
    Find the calls that open a file, the method open of an own class opens none.
    """
    modules = style_source.read_modules(source=source, with_tests=False)
    nodes = list(source.nodes)
    for _, tree in modules:
        nodes += style_tree.list_nodes(tree)
    methods: set[str] = set()
    for owner in (node for node in nodes if isinstance(node, ast.ClassDef)):
        methods.update(method.name for method in style_tree.list_methods(owner))

    # leave out the open of an own class and of a module
    imported = source.list_imported_names()
    calls: list[ast.Call] = []
    for node in source.find(ast.Call):
        attribute = getattr(node.func, "attr", "")
        foreign = style_tree.get_name(getattr(node.func, "value", None)) in imported
        method = attribute == "open" and "open" not in methods and not foreign
        if method or style_tree.get_name(node.func) == "open":
            calls.append(node)

    # expose the calls
    return calls


def check_encoding(source: style_source.Source) -> style_source.Places:
    """
    Check that text files are read and written as UTF-8.
    """
    opened = _find_opened_files(source)
    for node in source.find(ast.Call):
        whole = getattr(node.func, "attr", "") in ("read_text", "write_text")
        if node not in opened and not whole:
            continue

        # a binary file has no encoding
        keywords = {word.arg: ast.unparse(word.value) for word in node.keywords}
        modes = [] if whole else [ast.unparse(value) for value in node.args]
        modes.append(keywords.get("mode", ""))
        binary = any(BINARY_MODE.fullmatch(mode) for mode in modes)
        if not binary and "encoding" not in keywords:
            yield node.lineno, 'text file without encoding="utf-8"'


def check_closed_files(source: style_source.Source) -> style_source.Places:
    """
    Check that with closes every file and every server.
    """
    for node in _find_opened_files(source):
        if not isinstance(source.parents[node], ast.withitem):
            yield node.lineno, "file that is not opened with with"
    for node in source.find(ast.Call):
        served = SERVER_NAME.fullmatch(style_tree.get_name(node.func)) is not None
        if served and not isinstance(source.parents[node], ast.withitem):
            yield node.lineno, "server that is not opened with with, its port stays open"


def check_asserts(source: style_source.Source) -> style_source.Places:
    """
    Find assert in a program, tests have a rule of their own.
    """
    for node in source.find(ast.Assert):
        if not source.in_tests:
            yield node.lineno, "Python can leave out an assert, raise an error here"


def check_dangerous_calls(source: style_source.Source) -> style_source.Places:
    """
    Find calls that run a text as a program.
    """
    for node in source.find(ast.Call):
        name = style_tree.get_name(node.func)
        if name in DANGEROUS_CALLS:
            yield node.lineno, f"{name} can run what somebody else wrote"
        if any(word.arg == "shell" for word in node.keywords):
            yield node.lineno, "shell= can run what somebody else wrote"


def check_breakpoints(source: style_source.Source) -> style_source.Places:
    """
    Find what a search for a mistake has left.
    """
    for node in source.find(ast.Call):
        if style_tree.get_name(node.func) in ("breakpoint", "pdb.set_trace"):
            yield node.lineno, "breakpoint in finished code"


def check_try_blocks(source: style_source.Source) -> style_source.Places:
    """
    Find a try with more than the one step that can fail.
    """
    for node in source.find(ast.Try):
        steps = node.body
        if isinstance(steps[-1], (ast.Break, ast.Return)) and len(steps) > 1:
            steps = steps[:-1]
        if len(steps) > 1:
            yield steps[1].lineno, "a try holds one step, the others stand outside"
