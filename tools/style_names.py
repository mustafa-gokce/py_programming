"""
Check the names and what they stand for: the rules P-6.
"""

import ast
import builtins
import collections
import itertools
import re

import style_source
import style_tree

# shortened words, a name has the full one
ABBREVIATIONS = frozenset(
    "arr attr avg btn buf calc cfg char cnt conf ctx cur dir dst elem err func idx img"
    " info km len lst max min msg num obj param pos prev ptr req res ret src str temp"
    " tmp val".split()
)

# names of one letter that everybody knows, _ is a value that nobody needs
SHORT_NAMES = ("x", "y", "_")

# limits that do not say of what they are one
BARE_LIMITS = ("MAXIMUM", "MINIMUM", "LIMIT")

# other words for a limit, all limits begin with the same two
LIMIT_WORD = re.compile(r"(HIGH|LARG|LONG|LOW|SHORT|SMALL)EST(_\w+)?")

# modules with their constants that a project may keep beside its settings
FORMAT_NAME = re.compile(r"MARK_\w+|\w+_(KEY|ROUTE)")

LIMIT_NAME = re.compile(r"(MAXIMUM|MINIMUM)_(\w+_)?(?P<thing>[A-Z]+[^S]S)")  # a plural

# plurals that are units, a limit may end with them
UNITS = frozenset(
    "BYTES CENTIMETRES CENTS DAYS DEGREES EUROS GRAMS HOURS KILOGRAMS KILOMETRES LITRES"
    " METRES MILLIMETRES MILLISECONDS MINUTES MONTHS PIXELS POINTS SECONDS WEEKS"
    " YEARS".split()
)

# names that say when something was and not what it is
DAY_NAMES = ("today", "tomorrow", "yesterday")

COLLECTION_CALLS = ("dict", "list", "set", "sorted", "tuple")  # each one makes a new one
COLLECTION_HINT = re.compile(r"(dict|list|set|tuple)\b.*")  # the type of a collection

# what was done with a thing, or how it is beside others: stored, fastest
STATE_ENDING = re.compile(r"[a-z]+(ed|est)")

# words without this ending that also say only how a thing is
STATE_WORDS = frozenset(
    "bad big broken cheap chosen done double early empty found free full future given"
    " gone good hidden idle kept known large late left long lost low made missing new"
    " old open paid past present ready right sent short shown small sold spent taken"
    " unknown valid written wrong".split()
)

# things whose names end like these
NOUNS = frozenset(
    "bed chest deed feed forest guest harvest interest need nest quest red request rest"
    " seed shed speed test".split()
)

# words that only say which one of several it is, or that something came out
PLACE_WORD = re.compile(r"by_\w+|first|last|next|other|previous|result|second|third")

# calls that give a number, a text, a path, a moment or an object of an own class
PLAIN_CALL = re.compile(
    r"float|input|int|len|max|min|round|str|sum|datetime\.\w.*|(\w+\.)?[A-Z]\w*"
)

PLAIN_HINT = re.compile(r"float|int|str|pathlib\.Path|datetime\.\w+")  # types of a value

# calculations, the signs & and | also connect answers
ARITHMETIC = (ast.Add, ast.Sub, ast.Mult, ast.Div, ast.FloorDiv, ast.Mod, ast.Pow)

QUANTITY_LIMIT = re.compile(r"(\w+_)?([A-Z]+)_LIMIT")  # such as THROW_LIMIT

# verbs that begin the name and the docstring too, save_list does not say Write
SAME_VERBS = frozenset(
    "add clean create join load parse print read remove save send show split take".split()
)

SETTINGS_FOLDERS = ("case-studies/", "solutions/")  # projects with several modules

# verbs that say too little or have a fixed word in their place
WRONG_VERBS = {
    "do": "say what the function does",
    "handle": "write process",
    "make": "write create",
    "transmit": "write send",
    "update": "write maintain, or say what changes",
}

# constants for a time without the word that says which time
WRONG_PERIOD = re.compile(r"\w+_(MS|MSEC|SECS|TIME)")

# the words that say it, with the unit at the end
RIGHT_PERIOD = re.compile(r"\w+_(PERIOD|TIMEOUT|DELAY)_\w+")

START_ROUTE = "/"  # path of the request for the first page
ROUTE = re.compile(r"/\w[\w/]*")  # the path of another request, such as /add
PAGE_TEXT = re.compile(r">([^<>]*\w[^<>]*)<")  # what a page shows between two tags


def check_name_case(source: style_source.Source) -> style_source.Places:
    """
    Check snake_case, PascalCase and UPPER_CASE.
    """
    for row, name, node in style_source.list_new_names(source):
        plain = name.lstrip("_") or "_"
        upper = style_tree.UPPER_CASE.fullmatch(plain) is not None
        pascal = style_tree.PASCAL_CASE.fullmatch(plain) is not None
        if isinstance(node, ast.ClassDef):
            if not pascal or (upper and len(plain) > 1):
                yield row, f"the class {name} is not in PascalCase"
        elif not style_tree.SNAKE_CASE.fullmatch(plain):
            # constants and types stand outside of the functions
            outside = isinstance(node, ast.Name) and source.get_function(node) is None
            typed = pascal and style_tree.is_hint(source.parents.get(node))
            if not outside or not (upper or typed):
                yield row, f"{name} is not in snake_case"


def check_words(source: style_source.Source) -> style_source.Places:
    """
    Find shortened words and names of one letter.
    """
    for row, name, node in style_source.list_new_names(source):
        if _is_foreign_parameter(source=source, node=node):
            continue

        # divide the name at every _ and before every capital letter
        words = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", "_", name).lower().split("_")
        shortened = next((word for word in words if word in ABBREVIATIONS), "")
        if shortened:
            yield row, f"{shortened} in {name} is no full word"
        elif len(name) == 1 and name not in SHORT_NAMES:
            yield row, f"the name {name} says nothing"
        elif name in BARE_LIMITS:
            yield row, f"{name} does not say of what, write MAXIMUM_LENGTH"
        elif LIMIT_WORD.fullmatch(name):
            yield row, f"{name} is a limit, it begins with MINIMUM_ or MAXIMUM_"


def _is_foreign_parameter(source: style_source.Source, node: ast.AST) -> bool:
    """
    Get whether a class of the standard library may have named a parameter.
    """
    if not isinstance(node, ast.arg):
        return False

    # the method must belong to a class
    owner = source.parents.get(source.get_function(node))
    if not isinstance(owner, ast.ClassDef):
        return False

    # find the bases from another module
    names = [name for name in style_tree.get_bases(owner) if "." in name]

    # expose the answer, one foreign base is enough
    return any(not style_source.is_own_module(source=source, name=name) for name in names)


def check_hidden_names(source: style_source.Source) -> style_source.Places:
    """
    Find names that hide a function of Python or an imported module.
    """
    imported = source.list_imported_names()
    for row, name, node in style_source.list_new_names(source):
        # an attribute has its object in front
        owner = source.parents.get(node)
        inside = isinstance(owner, ast.ClassDef)
        if isinstance(node, ast.Name):
            inside = isinstance(source.parents.get(owner), ast.ClassDef)

        # a foreign class has chosen the name
        foreign = _is_foreign_parameter(source=source, node=node)
        if inside or foreign or isinstance(node, ast.Attribute):
            continue

        # find the name in Python and in the imports
        if hasattr(builtins, name) and not name.startswith("_"):
            yield row, f"{name} hides the {name} of Python"
        elif name in imported:
            yield row, f"{name} hides the module {name}"


def check_constants(source: style_source.Source) -> style_source.Places:
    """
    Find constants that get a second value.
    """
    imported = source.list_imported_names()
    seen: set[tuple[ast.AST | None, str]] = set()
    for node in sorted(source.find(ast.Name, ast.Attribute), key=style_tree.get_row):
        name = style_tree.get_name(node)

        # only a constant that gets a value counts
        constant = style_tree.UPPER_CASE.fullmatch(name.split(".")[-1])
        if not isinstance(node.ctx, ast.Store) or constant is None:
            continue

        # two classes may use the same name
        place = (source.get_class(node), name)
        counted = isinstance(source.parents[node], ast.AugAssign)
        if counted or place in seen or name.split(".")[0] in imported:
            yield node.lineno, f"the constant {name} gets another value"
        seen.add(place)


def check_private_names(source: style_source.Source) -> style_source.Places:
    """
    Find names with two _ at the start, and names of one file or class without any.
    """
    for row, name, _ in style_source.list_new_names(source):
        if re.fullmatch(r"__\w*[^_]_?", name):
            yield row, f"{name} starts with two _, one is enough"

    # the functions of a test belong to unittest
    if source.in_tests or source.name == "__init__":
        return

    # a function that no other file uses must say so, a test counts as another file
    used_names = style_source.list_foreign_names(source)
    for node in source.tree.body:
        name = node.name if isinstance(node, style_tree.FUNCTIONS) else "main"
        if name != "main" and not name.startswith("_") and name not in used_names:
            yield node.lineno, f"only this file uses {node.name}, write _{node.name}"
    yield from _check_private_methods(
        source=source,
        used_names=_list_foreign_uses(source),
    )


def _check_private_methods(
    source: style_source.Source,
    used_names: set[str],
) -> style_source.Places:
    """
    Find public methods that only their own class calls.
    """
    attributes = source.find(ast.Attribute)
    for owner in source.find(ast.ClassDef):
        inside = {node for node in ast.walk(owner) if isinstance(node, ast.Attribute)}
        inner_names = {node.attr for node in inside}
        outer_names = {node.attr for node in attributes if node not in inside}
        outer_names |= used_names
        for method in style_tree.list_methods(owner):
            name = method.name
            if _is_prescribed(source=source, method=method) or name.startswith("_"):
                continue

            # a method that others need is used outside of the class too
            if name in inner_names - outer_names:
                yield method.lineno, f"only its class uses {name}, write _{name}"


def _is_prescribed(source: style_source.Source, method: ast.AST) -> bool:
    """
    Get whether another class or Python itself asks for the name of a method.
    """
    foreign = style_source.FOREIGN_NAMES.fullmatch(method.name) is not None
    decorated = bool(method.decorator_list)

    # expose the answer, a property is an attribute and no method
    return foreign or decorated or _is_replaceable(source=source, function=method)


def _list_foreign_uses(source: style_source.Source) -> set[str]:
    """
    List the methods and attributes that the other files of the project use.
    """
    names: set[str] = set()
    for module, tree in style_source.read_modules(source=source, with_tests=True):
        nodes = style_tree.list_nodes(tree) if module != source.module else ()
        for node in nodes:
            if isinstance(node, ast.Attribute):
                names.add(node.attr)
            elif isinstance(node, ast.ImportFrom):
                names.update(name.name for name in node.names)

    # expose the names of all other files together
    return names


def check_questions(source: style_source.Source) -> style_source.Places:
    """
    Check that only a function has is_ in front, and that it gives True or False.
    """
    for row, name, node in style_source.list_new_names(source):
        if isinstance(node, style_tree.FUNCTIONS):
            result = style_tree.get_name(node.returns)
            if re.match(r"_?(has|can|should)_", name) and result == "bool":
                yield row, f"{name} is a question, its name starts with is_"
            if re.match(r"_?is_", name) and node.returns is not None and result != "bool":
                yield row, f"{name} does not give bool"
        elif re.match(r"_?(is|has|can)_", name):
            yield row, f"{name}: a value is an adjective such as open or connected"
        elif name.lower().endswith("_flag"):
            yield row, f"{name}: without _flag, a value is an adjective such as open"
        elif _is_state(name) and _is_plain(source=source, node=node):
            yield row, f"{name} sounds like True or False, write such as used_units"
        elif _is_place(name) and _is_plain(source=source, node=node):
            yield row, f"{name} does not say what it is, write such as first_order"


def _is_plain(source: style_source.Source, node: ast.AST) -> bool:
    """
    Get whether a name gets a number, a text, a path, a moment or an own object.
    """
    # a constant may have such a name, a mark of the board can be EMPTY
    if style_tree.UPPER_CASE.fullmatch(style_tree.get_name(node)):
        return False

    # a hint says the type
    hint = _get_hint(source=source, node=node)
    if hint:
        return PLAIN_HINT.fullmatch(hint) is not None

    # without a hint only the value is left
    value = getattr(source.parents.get(node), "value", None)
    calculated = isinstance(value, ast.BinOp) and isinstance(value.op, ARITHMETIC)
    text = isinstance(value, ast.JoinedStr)
    written = text or style_tree.is_constant(value, int, float, str)
    called = PLAIN_CALL.fullmatch(style_tree.get_called_name(value)) is not None

    # expose the answer
    return calculated or written or called


def _get_hint(source: style_source.Source, node: ast.AST) -> str:
    """
    Get the type hint of a parameter or a variable, or an empty text.
    """
    owner = source.parents.get(node)
    hint = getattr(node, "annotation", None) or getattr(owner, "annotation", None)

    # expose the hint as it is written
    return ast.unparse(hint) if hint is not None else ""


def check_counts(source: style_source.Source) -> style_source.Places:
    """
    Find numbers of things without _count, and types in the names of collections.
    """
    for row, name, node in style_source.list_new_names(source):
        if isinstance(node, style_tree.DEFINITIONS):
            continue

        # an object of an own class such as ShoppingList may have its name
        owner = source.parents.get(node)
        hint = getattr(node, "annotation", None) or getattr(owner, "annotation", None)
        kinds = [style_tree.get_called_name(getattr(owner, "value", None))]
        kinds.append(style_tree.get_name(hint))
        own = any(re.fullmatch(r"[A-Z]\w*", kind.split(".")[-1]) for kind in kinds)
        limit = LIMIT_NAME.fullmatch(name)
        whole = style_tree.is_constant(getattr(owner, "value", None), int)
        if re.match(r"_?(number|amount|count|total)_of_", name.lower()):
            yield row, f"{name} is a number of things, its name ends in _count"
        elif limit is not None and whole and limit["thing"] not in UNITS:
            yield row, f"{name} is a number of things, write MAXIMUM_ORDER_COUNT"
        elif name.lower() in DAY_NAMES and _is_collection(getattr(owner, "value", None)):
            yield row, f"{name} does not say of what, write such as today_orders"
        elif re.search(r"_(list|dict|set|string)$", name.lower()) and not own:
            yield row, f"{name} names its type, a list has a plural name"
        elif whole and _is_quantity_limit(source=source, row=row, name=name):
            yield row, f"{name} is a number of things, write MAXIMUM_ORDER_COUNT"
    yield from _check_collection_names(source)


def _is_quantity_limit(source: style_source.Source, row: int, name: str) -> bool:
    """
    Get whether a limit counts the things of its name.
    """
    limit = QUANTITY_LIMIT.fullmatch(name)
    if limit is None:
        return False

    # expose the answer, the comment names them: THROW_LIMIT = 3  # throws in one run
    return source.comments.get(row, "").startswith(f"# {limit[2].lower()}s")


def _check_collection_names(source: style_source.Source) -> style_source.Places:
    """
    Find collections whose name does not say what is in them.
    """
    for row, name, node in style_source.list_new_names(source):
        if isinstance(node, style_tree.DEFINITIONS):
            continue

        # the value or the type must say that it is a collection
        value = getattr(source.parents.get(node), "value", None)
        typed = COLLECTION_HINT.fullmatch(_get_hint(source=source, node=node))
        filled = typed is not None or _is_collection(value)

        # chosen alone could be anything, chosen_concerts says it
        if filled and (_is_state(name) or _is_place(name)):
            yield row, f"{name} does not say what is in it, write such as chosen_orders"


def _is_state(name: str) -> bool:
    """
    Get whether a name is only an adjective or a participle, as for True or False.
    """
    word = name.lower().strip("_")
    ending = STATE_ENDING.fullmatch(word) is not None and word not in NOUNS

    # expose the answer, a name of two words says more
    return ending or word in STATE_WORDS


def _is_place(name: str) -> bool:
    """
    Get whether a name only says which one of several things it is.
    """
    return PLACE_WORD.fullmatch(name.lower().strip("_")) is not None


def _is_collection(node: ast.AST | None) -> bool:
    """
    Get whether a value is a list, a tuple, a dictionary or a set.
    """
    if isinstance(node, ast.BinOp):
        return _is_collection(node.left) or _is_collection(node.right)

    # look at a value that is written in the code
    written = isinstance(node, style_tree.COLLECTIONS + (ast.Tuple,))

    # expose the answer, list(today_orders) is a collection too
    return written or style_tree.get_called_name(node) in COLLECTION_CALLS


def check_unchanged_values(source: style_source.Source) -> style_source.Places:
    """
    Find values that are written in the code and never change, but are no constants.
    """
    if source.in_tests:
        return

    # the content of a list may change in a function that gets it
    changers = _list_changers(source)
    for scope, names in style_source.list_scopes(source):
        changed = style_tree.list_changed_names(scope)
        changed |= _list_given(scope=scope, changers=changers)
        counts = [node.id for node in names]
        for node in names:
            statement = source.parents[node]
            value = getattr(statement, "value", None)

            # the value must be complete in the code
            fixed = isinstance(statement, ast.Assign) and style_tree.is_literal(value)
            if not fixed or not style_tree.SNAKE_CASE.fullmatch(node.id):
                continue

            # a collection that never changes is fixed, also when a branch chooses it
            filled = isinstance(value, (ast.List, ast.Tuple, ast.Dict, ast.Set))
            if node.id not in changed and (filled or counts.count(node.id) == 1):
                name = node.id.upper()
                yield node.lineno, f"{node.id} never changes, write {name} at the top"

    # look at the values that have no variable
    yield from _check_written_values(source)
    yield from _check_written_texts(source)


def _check_written_values(source: style_source.Source) -> style_source.Places:
    """
    Find values that stand inside a loop or a call and need a constant.
    """
    for loop in source.find(ast.For):
        written = isinstance(loop.iter, (ast.List, ast.Tuple))
        if written and style_tree.is_literal(loop.iter):
            yield loop.lineno, "the values of the loop are a constant without a name"

    # a text in the place of a missing value is part of the table
    for call in source.find(ast.Call):
        searched = getattr(call.func, "attr", "") == "get" and len(call.args) > 1
        text = call.args[1] if searched else None
        if style_tree.is_constant(text, str) and text.value:
            yield text.lineno, f'"{text.value}" is a constant without a name'


def _check_written_texts(source: style_source.Source) -> style_source.Places:
    """
    Find names of files, marks and sentences of a page that need a constant.
    """
    # folder / "report.txt" inside a function names a file
    for node in source.find(ast.BinOp):
        inside = source.get_function(node) is not None and isinstance(node.op, ast.Div)
        for part in (node.left, node.right) if inside else ():
            if style_tree.is_constant(part, str):
                yield part.lineno, f'"{part.value}" is a constant without a name'

    # a mark that several places of a table get is one thing
    marks = [
        statement.value
        for statement in source.find(ast.Assign)
        if isinstance(statement.targets[0], ast.Subscript)
        and style_tree.is_constant(statement.value, str)
    ]
    counts = collections.Counter(mark.value for mark in marks)
    for mark in marks:
        if counts[mark.value] > 1:
            yield mark.lineno, f'"{mark.value}" needs one constant for all its places'

    # the title of a page and its heading are often the same sentence
    for node in source.find(ast.JoinedStr, ast.Constant):
        if isinstance(source.parents[node], ast.JoinedStr):
            continue

        # look only at the written parts, a value in braces is no copy
        parts = node.values if isinstance(node, ast.JoinedStr) else [node]
        texts = [part.value for part in parts if style_tree.is_constant(part, str)]
        found_texts = itertools.chain.from_iterable(map(PAGE_TEXT.findall, texts))
        for text, count in collections.Counter(found_texts).items():
            if count > 1:
                message = f'"{text.strip()}" stands {count} times in the page'
                yield node.lineno, f"{message}, write a constant"


def _list_changers(source: style_source.Source) -> dict[str, list[tuple[int, str]]]:
    """
    List the own functions that change a collection of their caller: place and name.
    """
    changers: dict[str, list[tuple[int, str]]] = {}
    for prefix, tree in style_source.read_imported(source):
        for function in tree.body:
            if not isinstance(function, style_tree.FUNCTIONS):
                continue

            # only the parameters belong to the caller
            changed = style_tree.list_changed_names(function)
            parameters = enumerate(style_tree.list_parameters(function))
            changers[prefix + function.name] = [
                (place, part.arg) for place, part in parameters if part.arg in changed
            ]

    # expose the functions
    return changers


def _list_given(
    scope: ast.AST,
    changers: dict[str, list[tuple[int, str]]],
) -> set[str]:
    """
    List the variables that a scope gives to a function that changes them.
    """
    names: set[str] = set()
    for call in (node for node in ast.walk(scope) if isinstance(node, ast.Call)):
        values = {word.arg: word.value for word in call.keywords}
        for place, parameter in changers.get(style_tree.get_name(call.func), []):
            given = call.args[place] if place < len(call.args) else values.get(parameter)
            names.add(style_tree.get_name(given))

    # expose the names
    return names


def check_second_meanings(source: style_source.Source) -> style_source.Places:
    """
    Find variables whose second value has nothing to do with the first one.
    """
    for scope, names in style_source.list_scopes(source):
        known_names: set[str] = set()
        for node in names:
            statement = source.parents[node]
            plain = isinstance(statement, ast.Assign) and node.id != "_"
            plain = plain and source.parents[statement] is scope
            fresh = node.id not in style_tree.list_loaded(statement)
            if plain and fresh and node.id in known_names:
                yield node.lineno, f"{node.id} gets another meaning, use another name"
            known_names.add(node.id)


def check_unused_names(source: style_source.Source) -> style_source.Places:
    """
    Find variables and parameters that nobody uses.
    """
    for scope, names in style_source.list_scopes(source):
        loaded_names = style_tree.list_loaded(scope) | {"_"}
        function = isinstance(scope, style_tree.FUNCTIONS)
        unused_nodes = [node for node in reversed(names) if node.id not in loaded_names]
        rows = {node.id: node.lineno for node in unused_nodes}
        for name, row in rows.items():
            if function or style_tree.SNAKE_CASE.fullmatch(name):
                yield row, f"nobody uses {name}, a value that nobody needs is called _"
    for function in source.find(*style_tree.FUNCTIONS):
        if _is_replaceable(source=source, function=function):
            continue

        # every parameter must be read
        loaded_names = style_tree.list_loaded(function) | {"self", "cls", "_"}
        for parameter in style_tree.list_parameters(function):
            if parameter.arg not in loaded_names:
                yield parameter.lineno, f"nobody uses the parameter {parameter.arg}"
    yield from _check_dead_code(source)


def _is_replaceable(source: style_source.Source, function: ast.AST) -> bool:
    """
    Get whether the parameters of a method follow another class, or Python itself.
    """
    owner = source.parents[function]
    if not isinstance(owner, ast.ClassDef):
        return False

    # a base gives its parameters to the classes made from it
    bases = [style_tree.get_bases(node) for node in source.find(ast.ClassDef)]
    special = style_tree.SPECIAL_NAME.fullmatch(function.name) is not None
    derived = bool(style_tree.get_bases(owner))

    # expose the answer
    return special or derived or any(owner.name in names for names in bases)


def _check_dead_code(source: style_source.Source) -> style_source.Places:
    """
    Find constants, functions, classes and methods that nobody uses.
    """
    if source.module in style_source.list_unstarted(source):
        return

    # follow the uses from the guard and the tests
    used_names = style_source.list_used_names(source)
    for node in source.tree.body:
        name = style_tree.get_target_name(node)
        if isinstance(node, style_tree.DEFINITIONS) and node.name not in used_names:
            if not style_tree.is_test_case(node):
                yield node.lineno, f"nobody uses {node.name}"
        elif style_tree.UPPER_CASE.fullmatch(name) and name not in used_names:
            yield node.lineno, f"nobody uses the constant {name}"

    # a method of a foreign class is called by that class
    foreign = _list_foreign_uses(source)
    attributes = {node.attr for node in source.find(ast.Attribute)}
    for owner in source.find(ast.ClassDef):
        for method in style_tree.list_methods(owner):
            known = method.name in attributes | foreign
            replaceable = _is_replaceable(source=source, function=method)
            if not known and not replaceable and not source.in_tests:
                yield method.lineno, f"nobody uses the method {method.name}"


def check_settings(source: style_source.Source) -> style_source.Places:
    """
    Find constants of a project that stand in more than one module.
    """
    if not source.project.startswith(SETTINGS_FOLDERS) or source.in_tests:
        return

    # the settings themselves are the right place, a second program is one of its own
    if source.name == "settings" or _is_separate(source=source, tree=source.tree):
        return

    # the other modules must not have constants too
    constants = _list_settings(source.tree)
    others: list[str] = []
    for module, tree in style_source.read_modules(source=source, with_tests=False):
        separate = module == source.name or _is_separate(source=source, tree=tree)
        others += [module] if not separate and _list_settings(tree) else []
    if constants and others:
        name, row = constants[0]
        yield row, f"{others[0]} has constants too, {name} belongs to settings.py"


def _is_separate(source: style_source.Source, tree: ast.Module) -> bool:
    """
    Get whether a file is a program that uses no other module of the project.
    """
    nodes = [node for node in tree.body if isinstance(node, style_tree.IMPORTS)]
    names = itertools.chain.from_iterable(map(style_tree.list_imported, nodes))
    started = any(style_tree.is_guard(node) for node in tree.body)

    # expose the answer
    return started and not set(names) & set(source.modules)


def _list_settings(tree: ast.Module) -> list[tuple[str, int]]:
    """
    List the constants of a module that somebody may tune, each one with its row.
    """
    names = [(style_tree.get_target_name(node), node.lineno) for node in tree.body]
    names = [part for part in names if style_tree.UPPER_CASE.fullmatch(part[0])]

    # expose them without the names of a format
    return [part for part in names if not FORMAT_NAME.fullmatch(part[0])]


def check_keys(source: style_source.Source) -> style_source.Places:
    """
    Find keys and routes that stand as text at more than one place of the project.
    """
    if source.in_tests:
        return

    # a key must be read somewhere, a table alone has only its own words
    read_nodes: list[ast.Constant] = []
    written_nodes: list[ast.Constant] = []
    for _, tree in style_source.read_modules(source=source, with_tests=False):
        read_nodes += _list_read_keys(tree)
        written_nodes += _list_written_keys(tree)
    counts = collections.Counter(node.value for node in read_nodes + written_nodes)
    names = {node.value for node in read_nodes if counts[node.value] > 1}

    # find them in this file, a route needs its constant at once
    nodes = _list_read_keys(source.tree) + _list_written_keys(source.tree)
    nodes = [node for node in nodes if node.value in names]
    for comparison in source.find(ast.Compare):
        nodes += [node for node in ast.walk(comparison) if _is_route(node)]

    # the path of the first page is asked for and sent, one place alone may write it
    starts = _list_starts(source)
    nodes += starts if len(starts) > 1 else []
    for node in nodes:
        yield node.lineno, f'"{node.value}" needs one constant for all its places'


def _list_read_keys(tree: ast.Module) -> list[ast.Constant]:
    """
    List the texts that read a field, as in row["name"] and row.get("name").
    """
    nodes = style_tree.list_nodes(tree)
    keys = [node.slice for node in nodes if isinstance(node, ast.Subscript)]
    calls = [node for node in nodes if isinstance(node, ast.Call) and node.args]
    keys += [call.args[0] for call in calls if getattr(call.func, "attr", "") == "get"]

    # expose the texts, a key can also be a number or a variable
    return [node for node in keys if style_tree.is_constant(node, str)]


def _list_written_keys(tree: ast.Module) -> list[ast.Constant]:
    """
    List the texts that are keys of a written dictionary or names of a sent header.
    """
    nodes = style_tree.list_nodes(tree)
    tables = [node for node in nodes if isinstance(node, ast.Dict)]
    keys = list(itertools.chain.from_iterable(table.keys for table in tables))
    keys += [call.args[0] for call in nodes if _is_header(call)]

    # expose the texts
    return [node for node in keys if style_tree.is_constant(node, str)]


def _is_route(node: ast.AST) -> bool:
    """
    Get whether a text is the path of a request.
    """
    return style_tree.is_constant(node, str) and ROUTE.fullmatch(node.value) is not None


def _is_header(node: ast.AST) -> bool:
    """
    Get whether a node is the call that sends a header with its name and its value.
    """
    return isinstance(node, ast.Call) and getattr(node.func, "attr", "") == "send_header"


def _list_starts(source: style_source.Source) -> list[ast.Constant]:
    """
    List the places with the path of the first page: compared or sent in a header.
    """
    headers = [node for node in source.find(ast.Call) if _is_header(node)]
    owners = [*source.find(ast.Compare), *headers]
    parts = itertools.chain.from_iterable(map(ast.walk, owners))

    # expose the texts, the end of an address stands in neither of them
    return [
        part
        for part in parts
        if style_tree.is_constant(part, str) and part.value == START_ROUTE
    ]


def check_verbs(source: style_source.Source) -> style_source.Places:
    """
    Find functions and constants of a time without the fixed word for their work.
    """
    for function in source.find(*style_tree.FUNCTIONS):
        name = function.name.lstrip("_")
        verb = name.partition("_")[0]
        foreign = style_source.FOREIGN_NAMES.fullmatch(name) is not None
        if function.name.startswith("find_") and not source.in_tests:
            yield function.lineno, f"{function.name}: write get, find is a private search"
        elif re.fullmatch(r"(find|get)_\w+_by_\w+", name):
            yield function.lineno, f"{function.name}: write get_x_with_y"
        elif verb in WRONG_VERBS and not foreign and not source.in_tests:
            yield function.lineno, f"{function.name}: {WRONG_VERBS[verb]}"
        elif not _is_named_by_python(function):
            yield from _check_first_verb(function)
    for row, name, _ in style_source.list_new_names(source):
        if WRONG_PERIOD.fullmatch(name) and not RIGHT_PERIOD.fullmatch(name):
            yield row, f"{name} does not say which time: _PERIOD_, _TIMEOUT_ or _DELAY_"


def _is_named_by_python(function: ast.AST) -> bool:
    """
    Get whether Python asks for the name of a function, or its value gives it.
    """
    names = [ast.unparse(node) for node in function.decorator_list]
    attribute = any(re.fullmatch(r"property|\w+\.setter", name) for name in names)
    foreign = style_source.FOREIGN_NAMES.fullmatch(function.name) is not None

    # expose the answer
    return attribute or foreign or style_tree.SPECIAL_NAME.fullmatch(function.name)


def _check_first_verb(function: ast.AST) -> style_source.Places:
    """
    Check that the docstring of a function begins with the verb of its name.
    """
    first_word = (ast.get_docstring(function) or "").partition(" ")[0].lower()
    if not first_word:
        return

    # only what is called get_ or is_ gives a value and nothing else
    verb = function.name.strip("_").partition("_")[0]
    getting = verb in ("get", "is")

    # compare the two verbs
    if getting and first_word != "get":
        yield function.lineno, f"{function.name}: the docstring does not say Get"
    elif not getting and first_word == "get":
        yield function.lineno, f"{function.name}: the docstring says Get, the name {verb}"
    elif verb in SAME_VERBS and first_word != verb:
        yield function.lineno, f"{function.name}: the docstring says {first_word}"


def check_fixed_lists(source: style_source.Source) -> style_source.Places:
    """
    Find constants that are lists, a fixed list is a tuple.
    """
    for statement in source.tree.body:
        name = style_tree.get_target_name(statement)
        if not style_tree.UPPER_CASE.fullmatch(name):
            continue

        # a list inside a tuple could change as well
        parts = ast.walk(statement.value)
        if any(isinstance(part, (ast.List, ast.ListComp)) for part in parts):
            yield statement.lineno, f"the constant {name} is a list, write a tuple"
