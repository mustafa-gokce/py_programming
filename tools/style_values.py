"""
Check values, conditions and loops: the rules P-7.
"""

import ast
import re

import style_source
import style_tree

PLAIN_NUMBERS = (0, 1, 2)  # nothing, one and a pair explain themselves

# displays and generators with a loop inside
COMPREHENSIONS = (ast.ListComp, ast.DictComp, ast.SetComp, ast.GeneratorExp)

# they need names for their numbers
CALCULATIONS = (ast.Compare, ast.BinOp, ast.AugAssign)


def check_text_values(source: style_source.Source) -> style_source.Places:
    """
    Find texts that are put together without an f-string.
    """
    for node in source.find(ast.BinOp, ast.Call, ast.JoinedStr):
        if isinstance(node, ast.JoinedStr):
            part = isinstance(source.parents[node], ast.FormattedValue)
            written_parts = [style_tree.is_constant(value, str) for value in node.values]
            if not part and all(written_parts):
                yield node.lineno, "f-string without a value"
        elif isinstance(node, ast.Call):
            method = isinstance(node.func, ast.Attribute) and node.func.attr == "format"
            if method and style_tree.is_constant(node.func.value, str):
                yield node.lineno, "format() on a text, write an f-string"
        elif isinstance(node.op, ast.Mod) and style_tree.is_constant(node.left, str):
            yield node.lineno, "% on a text, write an f-string"
        elif isinstance(node.op, ast.Add):
            parts = (node.left, node.right)
            if "str" in [style_tree.get_called_name(part) for part in parts]:
                yield node.lineno, "+ with str(), write an f-string"


def _list_pairs(node: ast.Compare) -> list[tuple[ast.expr, ast.cmpop, ast.expr]]:
    """
    List the comparisons of a chain: the left side, the operator and the right side.
    """
    values = [node.left] + node.comparators

    # expose the triples
    return list(zip(values, node.ops, node.comparators))


def check_comparisons(source: style_source.Source) -> style_source.Places:
    """
    Check comparisons with None, True and False.
    """
    for node in source.find(ast.Compare):
        for left, operator, right in _list_pairs(node):
            pair = (left, right)
            empty = any(style_tree.is_constant(part, type(None)) for part in pair)
            same = isinstance(operator, (ast.Is, ast.IsNot))
            if any(style_tree.is_constant(part, bool) for part in pair):
                yield node.lineno, "comparison with True or False"
            elif isinstance(operator, (ast.Eq, ast.NotEq)) and empty:
                yield node.lineno, "None is compared with is or is not"
            elif same and not empty and isinstance(right, ast.Constant):
                yield node.lineno, "a value is compared with ==, not with is"


def check_choices(source: style_source.Source) -> style_source.Places:
    """
    Find conditions like answer == "y" or "Y", which are always true.
    """
    for node in source.find(ast.BoolOp):
        values = node.values
        compared = any(isinstance(value, ast.Compare) for value in values)
        if compared and any(style_tree.is_constant(value, str, int) for value in values):
            yield node.lineno, "a value alone is no condition, compare it too"


def check_emptiness(source: style_source.Source) -> style_source.Places:
    """
    Find questions for an empty value without if names or if not names.
    """
    for node in source.find(ast.Compare):
        for left, operator, right in _list_pairs(node):
            if _is_empty_question(left=left, operator=operator, right=right):
                yield node.lineno, "write if names: or if not names:"
    for node in source.find(ast.If, ast.While, ast.IfExp):
        test = node.test.operand if isinstance(node.test, ast.UnaryOp) else node.test
        if style_tree.get_called_name(test) == "len":
            yield node.test.lineno, "write if names: or if not names:"
        elif isinstance(test, ast.BinOp):
            yield node.test.lineno, "a calculation is no condition, compare it"


def _is_empty_question(left: ast.expr, operator: ast.cmpop, right: ast.expr) -> bool:
    """
    Get whether a comparison only asks whether something is empty.
    """
    if style_tree.is_empty_collection(right):
        return True

    # an empty text must only be compared for equality here
    equal = isinstance(operator, (ast.Eq, ast.NotEq))
    if style_tree.is_constant(right, str) and equal:
        return not right.value

    # the rest must be a comparison of a length
    length = style_tree.get_called_name(left) == "len"
    if not length or not style_tree.is_constant(right, int):
        return False

    # at least one is the same as not empty
    border = right.value == 1 and isinstance(operator, (ast.GtE, ast.Lt))

    # expose the answer
    return border or right.value == 0


def check_numbers(source: style_source.Source) -> style_source.Places:
    """
    Find numbers without a name, a test may write the numbers that it expects.
    """
    # a text that is cut by hand is wrong in a test too
    yield from _check_cut_ends(source)

    # a test shows the numbers as they are
    if source.in_tests:
        return

    # the values of an example call of an own function are free
    own = _list_own_names(source)
    for node in source.find(ast.Constant):
        if not style_tree.is_constant(node, int, float) or _is_named(
            source=source,
            node=node,
        ):
            continue

        # the minus sign belongs to the number
        owner = source.parents[node]
        owner = source.parents[owner] if isinstance(owner, ast.UnaryOp) else owner
        owner = source.parents[owner] if isinstance(owner, ast.keyword) else owner
        called = style_tree.get_called_name(owner)
        function = source.get_function(node)
        example = function is None or function.name == "main"
        free = isinstance(owner, ast.Call) and example and called.split(".")[-1] in own
        counted = isinstance(owner, CALCULATIONS + (ast.Call,)) and not free
        plain = node.value in PLAIN_NUMBERS or _is_form(owner)
        if called == "random.seed":
            yield node.lineno, "the seed has no name, write SEED"
        elif counted and not plain:
            yield node.lineno, f"the number {node.value} has no name"
        elif _is_unexplained_place(source=source, node=node, owner=owner) and not plain:
            yield node.lineno, f"no comment says what stands at the place {node.value}"


def _check_cut_ends(source: style_source.Source) -> style_source.Places:
    """
    Find comparisons with the start or the end of a text that is cut off by hand.
    """
    for node in source.find(ast.Compare):
        for left, _, right in _list_pairs(node):
            cut = getattr(left, "slice", None)
            outer = isinstance(cut, ast.Slice) and None in (cut.lower, cut.upper)

            # a piece from the middle has no method of its own
            if outer and style_tree.is_constant(right, str):
                yield node.lineno, "write startswith or endswith, not a piece of the text"


def _is_unexplained_place(
    source: style_source.Source,
    node: ast.AST,
    owner: ast.AST,
) -> bool:
    """
    Get whether a number is a place in a text or a list and its block has no comment.
    """
    if not isinstance(owner, (ast.Subscript, ast.Slice)):
        return False

    # go up to the first line of the block
    row = source.get_owner(node, ast.stmt).lineno
    while source.get_line(row - 1).strip() and not source.is_alone(row):
        row -= 1

    # expose the answer, the comment is the first line of the block
    return not source.is_alone(row)


def _is_named(source: style_source.Source, node: ast.AST) -> bool:
    """
    Get whether a number belongs to the value of a constant.
    """
    owner = source.get_owner(node, ast.stmt)
    name = style_tree.get_target_name(owner)

    # expose the answer
    return style_tree.UPPER_CASE.fullmatch(name) is not None


def _is_form(node: ast.AST) -> bool:
    """
    Get whether a comparison asks for the form of a row, such as len(row) != 3.
    """
    if not isinstance(node, ast.Compare):
        return False

    # len(text) < 10 is a limit
    called_names = [style_tree.get_called_name(part) for part in ast.walk(node)]
    equal = all(isinstance(part, (ast.Eq, ast.NotEq)) for part in node.ops)

    # expose the answer
    return "len" in called_names and equal


def _list_own_names(source: style_source.Source) -> set[str]:
    """
    List the names of the functions, classes and methods of the project.
    """
    names: set[str] = set()
    for _, tree in style_source.read_imported(source):
        for node in style_tree.list_nodes(tree):
            if isinstance(node, style_tree.DEFINITIONS):
                names.add(node.name)

    # expose the names
    return names


def check_nesting(source: style_source.Source) -> style_source.Places:
    """
    Find choices and comprehensions that do too much on one line.
    """
    for node in source.find(ast.IfExp):
        if isinstance(source.parents[node], ast.IfExp):
            yield node.lineno, "if ... else inside if ... else"
    for node in source.find(*COMPREHENSIONS):
        if len(node.generators) > 1 or len(node.generators[0].ifs) > 1:
            yield node.lineno, "comprehension with more than one for or one if"


def check_lambdas(source: style_source.Source) -> style_source.Places:
    """
    Find functions without a name that get a name.
    """
    for node in source.find(ast.Assign, ast.AnnAssign):
        if isinstance(node.value, ast.Lambda):
            yield node.lineno, "lambda with a name, write def"


def check_indexes(source: style_source.Source) -> style_source.Places:
    """
    Find loops over the places of a list.
    """
    for node in source.find(ast.For, ast.comprehension):
        if re.fullmatch(r"range\((0, )?len\([^()]*\)\)", ast.unparse(node.iter)):
            yield node.iter.lineno, "loop over range(len()), use the items or enumerate"


def check_changes_in_loops(source: style_source.Source) -> style_source.Places:
    """
    Find loops that change the collection they go through.
    """
    for loop in source.find(ast.For):
        name = re.sub(r"\.(items|keys|values)\(\)$", "", ast.unparse(loop.iter))
        for node in source.find(ast.stmt):
            if source.get_owner(node, ast.For) is not loop:
                continue

            # setting a value for a key that exists changes no order
            deleted = isinstance(node, ast.Delete) or not _is_item_change(node)
            changed = name in style_tree.list_changed_names(node) and deleted
            if changed and not style_tree.list_suites(node):
                if not _is_followed_by_exit(source=source, statement=node):
                    yield node.lineno, f"the loop changes {name} while it goes through it"


def _is_item_change(node: ast.stmt) -> bool:
    """
    Get whether a statement gives another value to a key or a place.
    """
    targets = style_tree.list_targets(node)

    # expose the answer
    return any(isinstance(target, ast.Subscript) for target in targets)


def _is_followed_by_exit(source: style_source.Source, statement: ast.stmt) -> bool:
    """
    Get whether the block of a statement leaves the loop at its end.
    """
    leaving = (ast.Break, ast.Return, ast.Raise)
    suites = style_tree.list_suites(source.parents[statement])

    # expose the answer, the last statement of the block decides
    return any(statement in suite and isinstance(suite[-1], leaving) for suite in suites)


def check_repeated_lists(source: style_source.Source) -> style_source.Places:
    """
    Find lists that hold the same inner list several times.
    """
    for node in source.find(ast.BinOp):
        for value in (node.left, node.right):
            items = value.elts if isinstance(value, ast.List) else []
            items = [item.left if isinstance(item, ast.BinOp) else item for item in items]
            nested = any(isinstance(item, style_tree.COLLECTIONS) for item in items)
            if isinstance(node.op, ast.Mult) and nested:
                yield node.lineno, "* repeats the same inner list, build it in a loop"


def check_hand_made_loops(source: style_source.Source) -> style_source.Places:
    """
    Find loops that only fill a list or only add up.
    """
    for loop in source.find(ast.For):
        statement = _get_only_step(loop)
        call = getattr(statement, "value", None)
        attribute = getattr(getattr(call, "func", None), "attr", "")
        if isinstance(statement, ast.Expr) and attribute == "append":
            yield loop.lineno, "the loop only fills a list, write a comprehension"
        elif isinstance(statement, ast.AugAssign) and statement.op.__class__ is ast.Add:
            if _is_number(source=source, node=statement.target):
                yield loop.lineno, "the loop only adds up, write sum or len"
        else:
            yield from _check_second_step(source=source, loop=loop)


def _check_second_step(source: style_source.Source, loop: ast.For) -> style_source.Places:
    """
    Find a sum of the items beside the other work of a loop.
    """
    if any(isinstance(node, (ast.Break, ast.Continue)) for node in ast.walk(loop)):
        return

    # only values that the loop gives, 1 counts something else
    names = [node.id for node in ast.walk(loop) if isinstance(node, ast.Name)]
    targets = [node for node in ast.walk(loop.target) if isinstance(node, ast.Name)]
    given_names = {node.id for node in targets}
    for node in loop.body:
        unpacked = isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Tuple)
        if unpacked and style_tree.list_loaded(node) <= given_names:
            given_names.update(style_tree.get_name(part) for part in node.targets[0].elts)
    for node in loop.body:
        added = isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Add)
        used_names = style_tree.list_loaded(node.value) if added else set()
        fitting = bool(used_names) and used_names <= given_names
        if fitting and names.count(style_tree.get_name(node.target)) == 1:
            if _is_number(source=source, node=node.target):
                yield node.lineno, "the loop also adds up, write sum above or below it"


def _get_only_step(loop: ast.For) -> ast.stmt | None:
    """
    Get the only statement of a loop, also when it stands under a condition.
    """
    body = loop.body
    if len(body) == 1 and isinstance(body[0], ast.If) and not body[0].orelse:
        body = body[0].body

    # expose the statement, None when there are more
    return body[0] if len(body) == 1 and not loop.orelse else None


def _is_number(source: style_source.Source, node: ast.expr) -> bool:
    """
    Get whether a variable begins with a number, sum adds nothing else.
    """
    name = style_tree.get_name(node)
    function = source.get_function(node)
    values = [
        statement.value
        for statement in source.find(ast.Assign)
        if style_tree.get_target_name(statement) == name
        and source.get_function(statement) is function
    ]

    # expose the answer
    return any(style_tree.is_constant(value, int, float) for value in values)


def check_searches(source: style_source.Source) -> style_source.Places:
    """
    Find loops that only answer whether one item or every item fits.
    """
    for owner in source.nodes:
        for suite in style_tree.list_suites(owner):
            for loop, statement in zip(suite, suite[1:]):
                step = _get_only_step(loop) if isinstance(loop, ast.For) else None
                if _is_answer(step) and _is_answer(statement):
                    yield loop.lineno, "the loop only searches, write any or all"


def _is_answer(node: ast.stmt | None) -> bool:
    """
    Get whether a statement gives True or False back.
    """
    return isinstance(node, ast.Return) and style_tree.is_constant(node.value, bool)


def check_written_forms(source: style_source.Source) -> style_source.Places:
    """
    Check how numbers, choices and counting steps are written.
    """
    for node in source.find(ast.Constant):
        text = ast.get_source_segment(source.text, node) or ""
        if style_tree.is_constant(node, int, float) and "_" in text:
            yield node.lineno, f"{text} is written without _"
        elif re.match(r"0x\w*[a-f]", text):
            yield node.lineno, f"the letters of {text} are capitals"
    for node in source.find(ast.Expr):
        if isinstance(node.value, ast.IfExp):
            yield node.lineno, "if ... else only chooses a value, write an if"
    for node in source.find(ast.IfExp):
        if _is_hand_made_minimum(node):
            yield node.lineno, "write min or max"
    for node in source.find(ast.Assign):
        name = ast.unparse(node.targets[0])
        counted = isinstance(node.value, ast.BinOp)
        operator = type(node.value.op) if counted else None
        if operator in (ast.Add, ast.Sub) and ast.unparse(node.value.left) == name:
            yield node.lineno, f"write {name} += or {name} -="


def _is_hand_made_minimum(node: ast.IfExp) -> bool:
    """
    Get whether a choice only takes the smaller or the larger of two values.
    """
    if not isinstance(node.test, ast.Compare) or len(node.test.ops) != 1:
        return False

    # both sides of the comparison must be the two values of the choice
    ordered = isinstance(node.test.ops[0], (ast.Lt, ast.LtE, ast.Gt, ast.GtE))
    sides = {ast.unparse(node.test.left), ast.unparse(node.test.comparators[0])}

    # expose the answer
    return ordered and sides == {ast.unparse(node.body), ast.unparse(node.orelse)}
