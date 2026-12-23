"""
Check the tests: the rules T.
"""

import ast
import collections
import itertools
import os
import re

import style_source
import style_tree

MINIMUM_WORD_COUNT = 3  # words behind test_, a name is a sentence
EXAMPLE_NAME = "test_full_tank_takes_no_water"  # what the messages show
MAXIMUM_ROW_COUNT = 5  # rows of a test without a blank line
EQUAL_STARTS = 3  # tests with the same first line, from here on setUp has it

SENTENCE = re.compile(r"\w.* .*\w")  # a text with at least two words
FIXTURE_NAME = re.compile(r"[A-Z].* test fixture\.")  # the docstring of a test class
NUMBERED_NAME = re.compile(r"[a-z_]+?_?\d+|\w+_[a-z]")  # tank1, tank_2 and tank_a

COMPARING_CALLS = ("self.assertEqual", "self.assertNotEqual")  # both with two values

OPENING_CALLS = ("open", "pathlib.Path")  # both begin with the path of a file

FILE_CALLS = ("open", "os.makedirs", "os.mkdir")  # the first value is the path

# methods of a path that need the file or change it
FILE_METHODS = (
    "mkdir",
    "open",
    "read_text",
    "rename",
    "touch",
    "unlink",
    "write_bytes",
    "write_text",
)

# comments that only name the parts of every test
EMPTY_COMMENT = re.compile(r"arrange|act|assert|given|when|then|set ?up|test")

# calls whose result is another one in every run
CHANGING_CALLS = re.compile(
    r"random\.\w+|datetime\.\w+\.(today|now)|time\.(time|localtime)|uuid\.\w+"
)


def _list_tests(source: style_source.Source) -> list[ast.AST]:
    """
    List the tests of a file.
    """
    functions = source.find(*style_tree.FUNCTIONS)
    tests = [function for function in functions if function.name.startswith("test")]

    # expose the methods of the classes with tests
    return [test for test in tests if style_tree.is_test_case(source.parents[test])]


def check_test_file(source: style_source.Source) -> style_source.Places:
    """
    Check that a test file belongs to a module and is run by python -m unittest.
    """
    if source.name.startswith("test_"):
        subject = source.name.removeprefix("test_")
        if subject not in ".".join(source.modules).split("."):
            yield 1, f"there is no module {subject} that it tests"
    for node in source.find(ast.Call):
        if style_tree.get_name(node.func) == "unittest.main":
            yield node.lineno, "unittest.main(), the command is python -m unittest"


def check_test_classes(source: style_source.Source) -> style_source.Places:
    """
    Check that tests stand in a class that unittest finds.
    """
    for node in source.tree.body if source.name.startswith("test_") else ():
        named = getattr(node, "name", "").lower().startswith("test")
        if isinstance(node, ast.ClassDef) and named != style_tree.is_test_case(node):
            yield node.lineno, "a class with tests is class TestName(unittest.TestCase)"
        elif isinstance(node, style_tree.FUNCTIONS) and named:
            yield node.lineno, "nobody runs a test outside of a class"


def check_test_names(source: style_source.Source) -> style_source.Places:
    """
    Check that the name of a test is a sentence, and find tests that nobody runs.
    """
    used_names = {node.attr for node in source.find(ast.Attribute)}
    for owner in filter(style_tree.is_test_case, source.find(ast.ClassDef)):
        for method in style_tree.list_methods(owner):
            name = method.name
            foreign = style_source.FOREIGN_NAMES.fullmatch(name) is not None
            known = foreign or name in used_names or name.startswith(("test_", "__"))
            if not known:
                yield method.lineno, f"nobody runs {name}, a test has test_"

            # the name of a test must say what is true
            words = name.removeprefix("test_").split("_")
            numbered = any(word.isdigit() for word in words)
            short = len(words) < MINIMUM_WORD_COUNT or numbered
            demanding = "must" in words or "should" in words
            if name.startswith("test_") and (short or demanding):
                yield method.lineno, f"{name} is no sentence, such as {EXAMPLE_NAME}"


def check_test_calls(source: style_source.Source) -> style_source.Places:
    """
    Check that a failed test can say what was wrong.
    """
    for node in source.find(ast.Assert):
        if source.in_tests:
            yield node.lineno, "assert shows no values, use self.assertEqual"
    for node in source.find(ast.Call):
        if style_tree.get_name(node.func) not in ("self.assertTrue", "self.assertFalse"):
            continue

        # both words must be there
        words = {word.arg: word.value for word in node.keywords}
        if node.args or set(words) != {"expr", "msg"}:
            yield node.lineno, "write expr= and msg=, a second value is only the message"
        elif isinstance(words["expr"], ast.Compare):
            yield node.lineno, "assertEqual, assertIn or assertLess shows both values"
    for call, first, _ in _list_comparisons(source):
        if isinstance(getattr(first, "slice", None), ast.Slice):
            yield call.lineno, "a failure shows only a cut piece, compare the whole value"


def check_empty_tests(source: style_source.Source) -> style_source.Places:
    """
    Find tests that check nothing.
    """
    for test in _list_tests(source):
        owner = source.get_class(test)
        helpers = [f"self.{method.name}" for method in style_tree.list_methods(owner)]
        names = [style_tree.get_called_name(node) for node in ast.walk(test)]
        checks = [name for name in names if re.search(r"\.(assert|fail)\w*$", name)]
        if not checks and not set(helpers) & set(names):
            yield test.lineno, f"{test.name} checks nothing"


def check_waiting(source: style_source.Source) -> style_source.Places:
    """
    Find tests that wait.
    """
    for node in source.find(ast.Call):
        name = style_tree.get_name(node.func)
        if source.in_tests and name in ("time.sleep", "input"):
            yield node.lineno, f"the test waits at {name}"


def check_equal_runs(source: style_source.Source) -> style_source.Places:
    """
    Find tests that depend on chance or on the clock.
    """
    if source.in_tests:
        yield from _check_places(source)

    # find the functions that use chance
    chances = _list_chances(source)
    for test in _list_tests(source):
        owner = source.get_class(test)
        starts = [part for part in style_tree.list_methods(owner) if part.name == "setUp"]
        nodes = [ast.walk(part) for part in starts + [test]]
        names = [_get_call(node) for node in itertools.chain.from_iterable(nodes)]
        chances |= {name for name in names if CHANGING_CALLS.fullmatch(name)}

        # the first call without a seed is enough
        name = next((name for name in names if name in chances), "")
        if name and "random.seed" not in names:
            yield test.lineno, f"{name} gives another result in every run, set a seed"


def _check_places(source: style_source.Source) -> style_source.Places:
    """
    Find files of the program that a test opens, its place depends on the command.
    """
    project = os.path.join(source.root, source.project)
    for call in (node for node in source.find(ast.Call) if node.args):
        path = call.args[0]
        if _get_call(call) not in OPENING_CALLS or not style_tree.is_constant(path, str):
            continue

        # a path that does not exist is only a name
        if os.path.exists(os.path.join(project, path.value)):
            yield call.lineno, f"{path.value} is no test file, use a temporary folder"

    # a file that the test itself makes beside the program is none either
    for call in source.find(ast.Call):
        method = isinstance(call.func, ast.Attribute) and call.func.attr in FILE_METHODS
        if _get_call(call) in FILE_CALLS and call.args:
            path = call.args[0]
            fixed = style_tree.is_constant(path, str)
        elif method:
            path = call.func.value
            fixed = False
        else:
            continue
        if fixed or _is_written_path(source=source, node=path, seen_names=()):
            yield call.lineno, f"{ast.unparse(path)} is not in a temporary folder"


def _is_written_path(
    source: style_source.Source,
    node: ast.AST,
    seen_names: tuple[str, ...],
) -> bool:
    """
    Get whether a path begins with a written text, also through the names of the file.
    """
    if isinstance(node, ast.BinOp):
        return _is_written_path(source=source, node=node.left, seen_names=seen_names)

    # a call must build the path from a text
    if _get_call(node) == "pathlib.Path" and node.args:
        first = node.args[0]
        written = style_tree.is_constant(first, str)
        return written or _is_written_path(
            source=source,
            node=first,
            seen_names=seen_names,
        )

    # the folder above a written path is written too
    if isinstance(node, ast.Attribute) and node.attr == "parent":
        return _is_written_path(source=source, node=node.value, seen_names=seen_names)

    # a name must have a value in this file
    name = style_tree.get_name(node)
    if not name or name in seen_names:
        return False

    # look at its values, a text alone is a path too
    values = _list_first_values(source=source, node=node)
    if any(style_tree.is_constant(value, str) for value in values):
        return True

    # expose the answer, one of them may be made from another path
    return any(
        _is_written_path(source=source, node=value, seen_names=seen_names + (name,))
        for value in values
    )


def _list_first_values(source: style_source.Source, node: ast.AST) -> list[ast.expr]:
    """
    List the values that a name gets in its function, or outside of all functions.
    """
    name = style_tree.get_name(node)
    values: list[ast.expr] = []
    for statement in source.find(ast.Assign):
        # an attribute has its value from another method, such as setUp
        near = source.get_function(statement) in (source.get_function(node), None)
        if style_tree.get_target_name(statement) == name and (near or "." in name):
            values.append(statement.value)

    # expose the values
    return values


def _get_call(node: ast.AST) -> str:
    """
    Get the name of the function that a node calls.
    """
    return style_tree.get_called_name(node)


def _list_chances(source: style_source.Source) -> set[str]:
    """
    List the functions of the project that use random numbers, also through another one.
    """
    calls: dict[str, set[str]] = {}
    for prefix, tree in style_source.read_imported(source):
        for node in tree.body:
            if prefix and isinstance(node, style_tree.FUNCTIONS):
                names = {_get_call(part) for part in ast.walk(node)}
                own = {f"{prefix}{name}" for name in names if "." not in name}
                calls[f"{prefix}{node.name}"] = names | own

    # go on until no function comes in any more
    chances = {name for name, used in calls.items() if _is_random(used)}
    while True:
        more = {name for name, used in calls.items() if used & chances} - chances
        if not more:
            break
        chances |= more

    # expose the functions
    return chances


def _is_random(names: set[str]) -> bool:
    """
    Get whether a function calls the module random without setting its seed.
    """
    used_names = [name for name in names if name.startswith("random.")]

    # expose the answer
    return bool(used_names) and "random.seed" not in names


def check_test_blocks(source: style_source.Source) -> style_source.Places:
    """
    Check that a long test has blocks, and that each one says what it is for.
    """
    for row, comment in source.comments.items() if source.in_tests else ():
        text = comment.strip("#: ").lower()
        if EMPTY_COMMENT.fullmatch(text):
            yield row, f'"{text}" says nothing, write what is prepared, done or expected'
    for test in _list_tests(source):
        rows = range(test.body[0].lineno, test.end_lineno + 1)
        blank_count = sum(not source.get_line(row).strip() for row in rows)
        code_count = sum(not source.is_alone(row) for row in rows) - blank_count
        if not blank_count and code_count > MAXIMUM_ROW_COUNT:
            yield test.lineno, f"{test.name} needs blocks: prepare, do, expect"
        elif blank_count and not _is_first_commented(source=source, body=test.body):
            yield test.body[0].lineno, "the first block of the test has no comment"


def _is_first_commented(source: style_source.Source, body: list[ast.stmt]) -> bool:
    """
    Get whether the first block has a comment, with and for may stand above it.
    """
    if source.is_alone(body[0].lineno - 1):
        return True

    # look into the statement
    inside = isinstance(body[0], (ast.With, ast.For))

    # expose the answer of the block inside
    return inside and _is_first_commented(source=source, body=body[0].body)


def check_fixture_docstrings(source: style_source.Source) -> style_source.Places:
    """
    Check that a class with tests says whose fixture it is.
    """
    for owner in filter(style_tree.is_test_case, source.find(ast.ClassDef)):
        docstring = style_tree.get_docstring(owner)
        text = docstring.value.value.strip() if docstring is not None else ""
        if not FIXTURE_NAME.fullmatch(text):
            yield owner.lineno, f'{owner.name} has no docstring "<Subject> test fixture."'


def check_equal_starts(source: style_source.Source) -> style_source.Places:
    """
    Find tests that begin with the same lines and have no setUp for them.
    """
    for owner in filter(style_tree.is_test_case, source.find(ast.ClassDef)):
        starts: dict[str, list[ast.AST]] = collections.defaultdict(list)
        for test in style_tree.list_methods(owner):
            first = test.body[0]
            head = first.items if isinstance(first, ast.With) else [first]
            if test.name.startswith("test_") and not _is_check(first):
                starts[" ".join(ast.unparse(part) for part in head)].append(test)
        for tests in starts.values():
            count = len(tests)
            if count >= EQUAL_STARTS:
                yield tests[0].lineno, f"{count} tests begin like this, move it to setUp"


def _is_check(statement: ast.stmt) -> bool:
    """
    Get whether a statement already checks something.
    """
    return ast.unparse(statement).startswith(("self.assert", "with self.assert"))


def check_loops_in_tests(source: style_source.Source) -> style_source.Places:
    """
    Find loops whose checks do not show the value of the loop.
    """
    for loop in source.find(ast.For):
        names = [style_tree.get_called_name(node) for node in ast.walk(loop)]
        checked = any(name.startswith("self.assert") for name in names)
        around = source.get_owner(loop, ast.With)
        shown = around is not None and "self.subTest" in ast.unparse(around.items[0])
        if source.in_tests and checked and "self.subTest" not in names and not shown:
            yield loop.lineno, "a failed check does not show the value, use self.subTest"


def check_floats(source: style_source.Source) -> style_source.Places:
    """
    Find floats that a test compares exactly.
    """
    for call, first, second in _list_comparisons(source):
        floats = [part for part in (first, second) if style_tree.is_constant(part, float)]
        if any(part.value for part in floats):
            yield call.lineno, "a calculated float is compared with assertAlmostEqual"


def _list_comparisons(
    source: style_source.Source,
) -> list[tuple[ast.Call, ast.expr, ast.expr]]:
    """
    List the calls of assertEqual with their two values.
    """
    calls = [node for node in source.find(ast.Call) if len(node.args) == 2]

    # expose each call with its values
    return [(call, *call.args) for call in calls if _get_call(call) in COMPARING_CALLS]


def check_expected_values(source: style_source.Source) -> style_source.Places:
    """
    Check that the result stands left and the expected value right.
    """
    for call, first, second in _list_comparisons(source):
        if style_tree.is_literal(first) and not style_tree.is_literal(second):
            yield call.lineno, "the result stands left, the expected value right"
    for row, name, node in style_source.list_new_names(source):
        numbered = NUMBERED_NAME.fullmatch(name) is not None
        if source.in_tests and numbered and isinstance(node, ast.Name):
            yield row, f"{name} says nothing, write such as first and second"


def check_found_values(source: style_source.Source) -> style_source.Places:
    """
    Find an item of a result that is used before the length is checked.
    """
    for test in _list_tests(source):
        checks = [node for node in ast.walk(test) if isinstance(node, ast.Expr)]
        for node in ast.walk(test):
            # only a place in a list needs the length, a key does not
            name = style_tree.get_name(getattr(node, "value", None))

            # the list must have a name
            placed = isinstance(node, ast.Subscript)
            if not placed or not name or not style_tree.is_constant(node.slice, int):
                continue

            # look at the checks above it
            pattern = re.compile(rf"self\.assert\w+\((len\({name}\)|{name}),")
            above = [part for part in checks if part.lineno < node.lineno]
            if not any(pattern.match(ast.unparse(part)) for part in above):
                yield node.lineno, f"check the length of {name} first"


def check_equal_texts(source: style_source.Source) -> style_source.Places:
    """
    Find sentences of the program that a test writes again.
    """
    if not source.in_tests:
        return

    # list what the functions of the program give to their caller
    texts: set[str] = set()
    patterns: list[str] = []
    for _, tree in style_source.read_modules(source=source, with_tests=False):
        texts |= _list_given_texts(tree)
        patterns += _list_text_patterns(tree)

    # a text inside a test must be no message and no part of one
    for node in _list_loose_texts(source):
        call = source.parents[node]
        searched = _get_call(call) == "self.assertIn" and call.args[0] is node
        if any(re.fullmatch(pattern, node.value) for pattern in patterns):
            yield node.lineno, "a message of the program, give it a constant at the top"
        elif searched and any(node.value in text for text in texts - {node.value}):
            yield node.lineno, "a part of a sentence of the program, use its constant"

    # find the texts that the test repeats
    seen: set[str] = set()
    for node in source.find(ast.Constant):
        if node.value in texts:
            yield node.lineno, "the text stands in the program too, use its constant"
        elif node.value in seen:
            yield node.lineno, "the text stands in the test two times, write a constant"

        # only a sentence for the user counts, the content of a file may come again
        text = node.value if isinstance(node.value, str) else ""
        ended = text.endswith((".", "!", "?"))
        seen |= {text} if ended and SENTENCE.search(text) else set()


def _list_loose_texts(source: style_source.Source) -> list[ast.Constant]:
    """
    List the texts of at least two words inside the functions of a test.
    """
    nodes = [node for node in source.find(ast.Constant) if source.get_function(node)]
    nodes = [node for node in nodes if style_tree.is_constant(node, str)]
    nodes = [node for node in nodes if SENTENCE.search(node.value)]

    # a part of an f-string has no value of its own
    inner = (ast.JoinedStr, ast.Expr)

    # expose the texts
    return [node for node in nodes if not isinstance(source.parents[node], inner)]


def _list_text_patterns(tree: ast.Module) -> list[str]:
    """
    List the messages that a module puts together, a pattern stands for each value.
    """
    patterns: list[str] = []
    for node in style_tree.list_nodes(tree):
        parts = node.values if isinstance(node, ast.JoinedStr) else []

        # a message begins with words, a row of a table with a value
        started = bool(parts) and style_tree.is_constant(parts[0], str)
        if started and SENTENCE.search(parts[0].value):
            texts = [getattr(part, "value", "") for part in parts]
            texts = [text if isinstance(text, str) else "" for text in texts]
            patterns.append("".join(re.escape(text) if text else ".+" for text in texts))

    # expose the patterns
    return patterns


def _list_given_texts(tree: ast.Module) -> set[str]:
    """
    List the sentences of a module that its functions use, main only prints.
    """
    nodes = style_tree.list_nodes(tree)
    functions = [node for node in nodes if isinstance(node, style_tree.FUNCTIONS)]
    functions = [function for function in functions if function.name != "main"]
    values: list[ast.AST] = []
    loaded_names: set[str] = set()
    for function in functions:
        values += style_tree.list_code(function)
        loaded_names |= style_tree.list_loaded(function)

    # add the constants of these functions
    values += [
        node for node in tree.body if style_tree.get_target_name(node) in loaded_names
    ]
    texts: set[str] = set()
    for value in values:
        parts = [part for part in ast.walk(value) if style_tree.is_constant(part, str)]
        texts.update(part.value for part in parts)

    # expose the texts with at least two words
    return {text for text in texts if SENTENCE.search(text)}
