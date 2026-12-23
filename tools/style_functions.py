"""
Check the functions: the rules P-4.
"""

import ast
import itertools
import re

import format_python
import style_source
import style_tree

MAXIMUM_ROW_COUNT = 40  # rows of a function, from def to the last line

# how the docstring of a function starts, a new verb is added here
VERBS = (
    "Add",
    "Answer",
    "Ask",
    "Book",
    "Build",
    "Calculate",
    "Cancel",
    "Carry",
    "Change",
    "Check",
    "Choose",
    "Clean",
    "Close",
    "Collect",
    "Compare",
    "Compile",
    "Convert",
    "Copy",
    "Count",
    "Create",
    "Deliver",
    "Describe",
    "Divide",
    "Do",
    "Draw",
    "Empty",
    "Fill",
    "Find",
    "Format",
    "Get",
    "Give",
    "Join",
    "Keep",
    "List",
    "Listen",
    "Load",
    "Maintain",
    "Mark",
    "Move",
    "Notify",
    "Open",
    "Parse",
    "Pay",
    "Plan",
    "Play",
    "Prepare",
    "Print",
    "Process",
    "Put",
    "Read",
    "Remember",
    "Register",
    "Remove",
    "Rename",
    "Repair",
    "Repeat",
    "Replace",
    "Run",
    "Save",
    "Send",
    "Serve",
    "Set",
    "Show",
    "Sort",
    "Split",
    "Start",
    "Stop",
    "Take",
    "Translate",
    "Turn",
    "Undo",
    "Use",
    "Write",
)

# how the docstring of a class does not start, it says what the object is
CLASS_VERBS = (
    "Answer",
    "Construct",
    "Create",
    "Handle",
    "Hold",
    "Keep",
    "Manage",
    "Represent",
    "Store",
    "This",
)

# the end of a sentence and the start of the next one
TWO_SENTENCES = re.compile(r"[a-z0-9)\]\"]\.\s+[A-Z]")

# methods that change a file or a folder at once
WORKING_METHODS = (
    "mkdir",
    "rename",
    "replace",
    "rmdir",
    "touch",
    "unlink",
    "write_bytes",
    "write_text",
)

NAMED_KINDS = (ast.Name, ast.Attribute)  # a variable and an attribute
HINTED_KINDS = (ast.Assign, ast.AnnAssign)  # both can give a variable its first value

# functions of the standard library that also stop the program or the function
STOPPING_CALLS = ("parser.error", "sys.exit")


def check_hints(source: style_source.Source) -> style_source.Places:
    """
    Check that the parameters and the result of every function have a type hint.
    """
    for function in source.find(*style_tree.FUNCTIONS):
        parameters = style_tree.list_parameters(function)
        method = isinstance(source.parents[function], ast.ClassDef)
        if method and "staticmethod" not in style_tree.list_decorators(function):
            parameters = parameters[1:]
        for parameter in parameters:
            if parameter.annotation is None:
                yield parameter.lineno, f"the parameter {parameter.arg} has no type hint"
        if function.returns is None:
            yield function.lineno, f"the result of {function.name} has no type hint"


def check_variable_hints(source: style_source.Source) -> style_source.Places:
    """
    Find variables with a hint that they do not need, and empty ones without a hint.
    """
    for node in source.find(ast.AnnAssign):
        field = isinstance(source.parents[node], ast.ClassDef)
        if not field and not style_tree.is_empty_collection(node.value):
            yield node.lineno, "type hint of a variable that is no empty collection"

    # an empty collection does not show what will be in it
    for function in source.find(*style_tree.FUNCTIONS):
        hinted_names = {part.arg for part in style_tree.list_parameters(function)}
        parts = [node for node in ast.walk(function) if isinstance(node, HINTED_KINDS)]
        hinted_names |= {
            style_tree.get_target_name(node)
            for node in parts
            if isinstance(node, ast.AnnAssign)
        }
        for node in parts:
            name = style_tree.get_target_name(node)
            variable = re.fullmatch(r"\w+", name) is not None and name not in hinted_names
            if variable and style_tree.is_empty_collection(node.value):
                yield node.lineno, f"the empty {name} needs a hint of what is in it"


def check_docstrings(source: style_source.Source) -> style_source.Places:
    """
    Check that every function and class has a docstring, only tests need none.
    """
    for node in source.find(*style_tree.DEFINITIONS):
        named = source.in_tests and _is_named_by_unittest(source=source, node=node)
        if not named and style_tree.get_docstring(node) is None:
            yield node.lineno, f"{node.name} has no docstring"

    # find descriptions of a class that say what somebody does
    for node in source.find(ast.ClassDef):
        docstring = style_tree.get_docstring(node)
        text = docstring.value.value.strip() if docstring is not None else ""
        word = text.partition(" ")[0]
        if word.removesuffix("s") in CLASS_VERBS or word in CLASS_VERBS:
            message = f"say what a {node.name} is, do not start with {word}"
            yield docstring.lineno + 1, message


def _is_named_by_unittest(source: style_source.Source, node: ast.AST) -> bool:
    """
    Get whether unittest finds a test, its class or a fixture by its name.
    """
    if style_tree.is_test_case(node):
        return True

    # every helper has a name of its own
    method = isinstance(source.parents[node], ast.ClassDef)
    fixture = style_source.FOREIGN_NAMES.fullmatch(node.name) is not None

    # expose the answer for a method
    return method and (fixture or node.name.startswith("test"))


def check_docstring_form(source: style_source.Source) -> style_source.Places:
    """
    Check that a docstring has its quotes on own lines and one sentence on each line.
    """
    for node in source.find(ast.Module, *style_tree.DEFINITIONS):
        docstring = style_tree.get_docstring(node)
        if docstring is None:
            continue

        # find the lines between the quotes
        first = docstring.lineno
        rows = range(first + 1, docstring.end_lineno)

        # the quotes must stand alone
        ends = (source.get_line(first), source.get_line(docstring.end_lineno))
        if not rows or [end.strip() for end in ends] != ['"""', '"""']:
            yield first, 'the """ do not stand on their own lines'
            continue

        # check the lines between them
        lines = [source.get_line(row) for row in rows]
        if not lines[0].strip() or not lines[-1].strip():
            yield first, "blank line at the edge of a docstring"
        if re.match(r"[a-z]+ ", lines[0].strip()):
            yield first + 1, "the first sentence starts with a small letter"
        yield from _check_sentences(
            rows=list(zip(rows, lines)),
            indentation=docstring.col_offset,
            free=isinstance(node, ast.Module),
        )


def _check_sentences(
    rows: list[tuple[int, str]],
    indentation: int,
    free: bool,
) -> style_source.Places:
    """
    Check the lines of a docstring, the one of a file may have free lines too.
    """
    for row, text in rows:
        line = text[indentation:]
        if free and (not line or line.startswith(" ")):
            continue

        # a function has no lists and no empty lines
        if not line.strip() or re.match(r"\s|[-*:@]|\d+\.", line):
            yield row, "empty line or list, a docstring has one sentence on each line"
        elif not line.endswith((".", "!", "?", ":") if free else (".", "!", "?")):
            yield row, "sentence without a full stop"
        elif TWO_SENTENCES.search(line):
            yield row, "two sentences on one line"


def check_defaults(source: style_source.Source) -> style_source.Places:
    """
    Find default values that all calls would share.
    """
    for function in source.find(*style_tree.FUNCTIONS, ast.Lambda):
        for default in function.args.defaults + function.args.kw_defaults:
            shared = isinstance(default, style_tree.COLLECTIONS)
            if shared or style_tree.is_empty_collection(default):
                yield default.lineno, "all calls would share this default value, use None"


def check_keywords(source: style_source.Source) -> style_source.Places:
    """
    Find calls of own functions and classes with several values and without their names.
    """
    names: set[str] = set()
    for prefix, tree in style_source.read_imported(source):
        names |= {prefix + name for name in _list_signatures(tree)}
    for call in source.find(ast.Call):
        name = style_tree.get_name(call.func)
        starred = any(isinstance(value, ast.Starred) for value in call.args)
        if name in names and len(call.args) > 1 and not starred:
            yield call.lineno, f"{name} gets several values without their names"


def _list_signatures(tree: ast.Module) -> list[str]:
    """
    List the functions and classes of a module that can get their values by name.
    """
    names: list[str] = []
    for node in tree.body:
        open_values = isinstance(node, style_tree.FUNCTIONS) and node.args.vararg is None
        if open_values and not node.args.posonlyargs:
            names.append(node.name)
        elif isinstance(node, ast.ClassDef):
            methods = [method.name for method in style_tree.list_methods(node)]
            created = node.decorator_list or "__init__" in methods
            names.extend([node.name] if created else [])

    # expose the names
    return names


def check_early_leaving(source: style_source.Source) -> style_source.Places:
    """
    Find an else after a block that has left, and an else that only leaves.
    """
    for node in source.find(ast.If):
        if not node.orelse:
            continue

        # the else of an elif chain is only a choice between equal branches
        row = _find_else(source=source, node=node)
        chained = source.get_line(row).lstrip().startswith("elif")
        inner = source.get_line(node.lineno).lstrip().startswith("elif")
        if isinstance(node.body[-1], style_tree.LEAVING):
            yield row, "else or elif after the function or the loop was left"
        elif not chained and not inner and _is_refusal(node.orelse):
            yield row, "else that only leaves, check first and leave early"
    yield from _check_late_requirements(source)
    yield from _check_early_work(source)


def _check_early_work(source: style_source.Source) -> style_source.Places:
    """
    Find a step that already changes a file or a folder above a check that can refuse.
    """
    for function in source.find(*style_tree.FUNCTIONS):
        changed = False
        for statement in function.body if not source.in_tests else ():
            call = statement.value if isinstance(statement, ast.Expr) else None
            changed |= getattr(getattr(call, "func", None), "attr", "") in WORKING_METHODS

            # a refusal after the work leaves half of it behind
            leaving = isinstance(statement, ast.If) and not statement.orelse
            if changed and leaving and _is_refusal(statement.body):
                yield statement.lineno, "the work above comes after this check"


def _check_late_requirements(source: style_source.Source) -> style_source.Places:
    """
    Find loops over a collection that is checked only below them.
    """
    for owner in source.nodes:
        for suite in style_tree.list_suites(owner):
            used_names: set[str] = set()
            for statement in suite:
                checked = isinstance(statement, ast.If)
                test = ast.unparse(statement.test) if checked else ""
                name = test.removeprefix("not ")
                if test.startswith("not ") and name in used_names:
                    yield statement.lineno, f"check {name} before the loop over it"

                # a collection that the program changes may be checked again
                used_names -= {style_tree.get_target_name(statement)}
                looped = isinstance(statement, ast.For)
                used_names |= {style_tree.get_name(statement.iter)} if looped else set()


def _find_else(source: style_source.Source, node: ast.If) -> int:
    """
    Find the row of the else or the elif of an if.
    """
    row = node.orelse[0].lineno
    while row > node.lineno and not re.match(r"\s*(else|elif)\b", source.get_line(row)):
        row -= 1

    # expose the row
    return row


def _is_refusal(block: list[ast.stmt]) -> bool:
    """
    Get whether a block only leaves the function, with a message at most.
    """
    return isinstance(block[-1], (ast.Return, ast.Raise)) and len(block) <= 2


def check_returns(source: style_source.Source) -> style_source.Places:
    """
    Find functions that return a value only sometimes.
    """
    for function in source.find(*style_tree.FUNCTIONS):
        returns = [
            node
            for node in source.find(ast.Return)
            if source.get_function(node) is function
        ]
        if not any(node.value is not None for node in returns):
            continue

        # every end must have a value
        for node in returns:
            if node.value is None:
                yield node.lineno, "return without a value in a function that gives one"
        if not style_tree.is_leaving(function.body):
            yield function.lineno, f"{function.name} gives a value, but not at its end"


def check_globals(source: style_source.Source) -> style_source.Places:
    """
    Find functions that change variables outside of them.
    """
    for node in source.find(ast.Global, ast.Nonlocal):
        yield node.lineno, "the function changes a variable outside of it"


def check_double_names(source: style_source.Source) -> style_source.Places:
    """
    Find definitions that silently replace another one.
    """
    for owner in source.find(ast.Module, ast.ClassDef):
        names: set[str] = set()
        for node in owner.body:
            # a decorator such as the setter of a property needs the same name
            if isinstance(node, style_tree.DEFINITIONS) and not node.decorator_list:
                if node.name in names:
                    yield node.lineno, f"{node.name} is defined twice, the first is lost"
                names.add(node.name)


def check_first_words(source: style_source.Source) -> style_source.Places:
    """
    Check that the docstring of a function starts with a verb.
    """
    for function in source.find(*style_tree.FUNCTIONS):
        docstring = style_tree.get_docstring(function)
        if docstring is None:
            continue

        # the first word must be in the list
        word = re.split(r"\W", docstring.value.value.strip(), maxsplit=1)[0]
        if word not in VERBS:
            row = docstring.lineno + 1
            yield row, f"a docstring starts with a verb such as Get, not with {word}"


def check_changed_parameters(source: style_source.Source) -> style_source.Places:
    """
    Find parameters that get another value.
    """
    for node in source.find(ast.Name):
        function = source.get_function(node)
        if function is None or not isinstance(node.ctx, ast.Store):
            continue

        # a parameter must keep its value, also when it only counts
        if node.id in [part.arg for part in style_tree.list_parameters(function)]:
            message = f"the parameter {node.id} gets another value, use another name"
            yield node.lineno, message


def check_lost_results(source: style_source.Source) -> style_source.Places:
    """
    Find calls of own functions and methods whose result is lost.
    """
    functions: set[str] = set()
    for prefix, tree in style_source.read_imported(source):
        parts = [part for part in tree.body if isinstance(part, style_tree.FUNCTIONS)]
        functions |= {prefix + part.name for part in parts if _is_answering(part)}
    methods = _list_answering_methods(source)
    for node in source.find(ast.Expr):
        if not isinstance(node.value, ast.Call) or _is_expected_error(
            source=source,
            node=node,
        ):
            continue

        # the name of a method stands behind the last point
        name = style_tree.get_called_name(node.value)
        attribute = getattr(node.value.func, "attr", "")
        if name in functions or attribute in methods:
            shown = name or attribute
            yield node.lineno, f"the result of {shown} is lost, use it or write _ ="


def _is_answering(function: ast.AST) -> bool:
    """
    Get whether a function gives a value, by its hint or by its return.
    """
    if function.returns is not None:
        return ast.unparse(function.returns) not in ("None", "'None'")

    # look at the returns, a program before the hints has none
    returns = [node for node in ast.walk(function) if isinstance(node, ast.Return)]

    # expose the answer
    return any(node.value is not None for node in returns)


def _list_answering_methods(source: style_source.Source) -> set[str]:
    """
    List the names of methods that give a value in every class that has them.
    """
    answers: dict[str, bool] = {}
    for _, tree in style_source.read_modules(source=source, with_tests=False):
        nodes = style_tree.list_nodes(tree)
        for owner in (node for node in nodes if isinstance(node, ast.ClassDef)):
            for method in style_tree.list_methods(owner):
                known = answers.get(method.name, True)
                answers[method.name] = known and _is_answering(method)

    # a list or a dictionary has some of the names too
    foreign = set(style_tree.CHANGING_METHODS)

    # expose the names
    return {name for name, answer in answers.items() if answer} - foreign


def _is_expected_error(source: style_source.Source, node: ast.AST) -> bool:
    """
    Get whether a test calls something only for its error.
    """
    owner = source.get_owner(node, ast.With)
    calls = [item.context_expr for item in owner.items] if owner is not None else []
    names = [style_tree.get_called_name(call) for call in calls]

    # expose the answer
    return any(name.startswith("self.assertRaises") for name in names)


def check_function_length(source: style_source.Source) -> style_source.Places:
    """
    Find functions that are too long for one screen.
    """
    for function in source.find(*style_tree.FUNCTIONS):
        row_count = function.end_lineno - function.lineno + 1
        if row_count > MAXIMUM_ROW_COUNT:
            message = f"has {row_count} rows, {MAXIMUM_ROW_COUNT} are allowed"
            yield function.lineno, f"{function.name} {message}"


def check_requirements(source: style_source.Source) -> style_source.Places:
    """
    Check that every requirement is a block of its own, together with its value.
    """
    for owner in source.nodes:
        for suite in style_tree.list_suites(owner):
            for block, before in _list_blocks(source=source, suite=suite):
                yield from _check_requirement(source=source, block=block, before=before)


def _list_blocks(
    source: style_source.Source,
    suite: list[ast.stmt],
) -> list[tuple[list[ast.stmt], ast.stmt | None]]:
    """
    List the blocks between the blank lines, each one with the statement above it.
    """
    blocks = [[suite[0]]]
    for previous, statement in itertools.pairwise(suite):
        rows = range(previous.end_lineno + 1, statement.lineno)
        if any(not source.get_line(row).strip() for row in rows):
            blocks.append([])
        blocks[-1].append(statement)

    # a docstring is no block
    if format_python.is_docstring(blocks[0][0]):
        _ = blocks[0].pop(0)
    blocks = [block for block in blocks if block]
    previous_statements = [None] + [block[-1] for block in blocks]

    # expose each block with the last statement of the one before
    return list(zip(blocks, previous_statements))


def _list_refused(source: style_source.Source, test: ast.expr) -> set[str]:
    """
    List the parameters that a condition with or compares with their limits.
    """
    function = source.get_function(test)
    if function is None or not isinstance(test, ast.BoolOp):
        return set()

    # a parameter must stand alone on the left side of its comparison
    names = {part.arg for part in style_tree.list_parameters(function)}
    values = test.values if isinstance(test.op, ast.Or) else []
    left_values = [value.left for value in values if isinstance(value, ast.Compare)]

    # expose the parameters
    return {style_tree.get_name(value) for value in left_values} & names


def _check_requirement(
    source: style_source.Source,
    block: list[ast.stmt],
    before: ast.stmt | None,
) -> style_source.Places:
    """
    Check the requirements of one block.
    """
    for index, statement in enumerate(block):
        if not isinstance(statement, ast.If) or statement.orelse:
            continue

        # only a block that leaves is a requirement
        if not _is_stopping(statement.body[-1]):
            continue

        # two parameters are two requirements
        if len(_list_refused(source=source, test=statement.test)) > 1:
            yield statement.lineno, "one requirement each, write a block for every value"

        # the value of the requirement may stand above it, and nothing else
        near = index == 1 and _list_values(block[0]) & _list_used(statement)
        if index > 0 and not near:
            yield statement.lineno, "the check needs a block of its own with its comment"
        elif index == 0 and _list_values(before) & _list_used(statement.test):
            yield statement.lineno, "a value and its check are one block"

        # the work begins in the next block
        ended = not isinstance(statement.body[-1], (ast.Break, ast.Continue))
        if ended and index + 1 < len(block):
            row = block[index + 1].lineno
            yield row, "a blank line and a comment stand below the check"


def _list_used(node: ast.AST) -> set[str]:
    """
    List the variables and attributes in a part of a program.
    """
    parts = ast.walk(node)

    # expose them as they are written
    return {ast.unparse(part) for part in parts if isinstance(part, NAMED_KINDS)}


def _is_stopping(statement: ast.stmt) -> bool:
    """
    Get whether a statement leaves the function or the loop, or stops the program.
    """
    if isinstance(statement, style_tree.LEAVING):
        return True

    # only a call is left
    call = statement.value if isinstance(statement, ast.Expr) else None

    # expose the answer
    return style_tree.get_called_name(call) in STOPPING_CALLS


def _list_values(statement: ast.stmt | None) -> set[str]:
    """
    List the names that a plain assignment makes, nothing for another statement.
    """
    if not isinstance(statement, (ast.Assign, ast.AnnAssign)):
        return set()

    # an empty list that is filled later is no value to check
    if style_tree.is_empty_collection(statement.value):
        return set()

    # find all names, also those of a tuple
    names: set[str] = set()
    for target in style_tree.list_targets(statement):
        parts = target.elts if isinstance(target, ast.Tuple) else [target]
        names |= {ast.unparse(part) for part in parts}

    # expose the names
    return names
