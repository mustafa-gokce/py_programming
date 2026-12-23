"""
Check the classes: the rules P-8.
"""

import ast
import functools
import itertools
import re

import style_source
import style_tree

# what a named tuple offers to everybody, the _ only keeps it apart from the fields
TUPLE_NAMES = ("_asdict", "_fields", "_field_defaults", "_make", "_replace")

OWN_OBJECTS = ("self", "cls", "other", "super()")  # a method may ask them everything

STARTS = ("__init__", "__post_init__", "setUp", "setUpClass")  # they give first values

# calls that can fail, so a constructor leaves them to another method
FAILING_CALLS = re.compile(
    r"(\w+\.)*(open|read_text|write_text|mkdir|connect|bind|unlink|rename)|json\.load"
)


def check_attributes(source: style_source.Source) -> style_source.Places:
    """
    Find attributes that a class gets after its __init__.
    """
    for owner in source.find(ast.ClassDef):
        methods = style_tree.list_methods(owner)
        known_names = {method.name for method in methods} | _list_fields(owner)

        # an __init__ that sets a property gives its value to the method behind it
        setters = tuple(part.name for part in methods if style_tree.is_setter(part))
        later_nodes: list[ast.Attribute] = []
        for method in methods:
            stored_nodes = _list_stored(method)
            if method.name in STARTS + setters:
                known_names |= {node.attr for node in stored_nodes}
            else:
                later_nodes += stored_nodes

        # a derived class may use the attributes of its base
        for node in later_nodes:
            if node.attr not in known_names and not style_tree.get_bases(owner):
                yield node.lineno, f"the attribute {node.attr} is not made in __init__"


def _list_fields(owner: ast.ClassDef) -> set[str]:
    """
    List the names that stand directly in a class.
    """
    return {style_tree.get_target_name(node) for node in owner.body}


def _list_stored(method: ast.AST) -> list[ast.Attribute]:
    """
    List the places where a method gives a value to an attribute of self.
    """
    nodes = [node for node in ast.walk(method) if isinstance(node, ast.Attribute)]
    stored_nodes = [node for node in nodes if isinstance(node.ctx, ast.Store)]

    # expose the ones of the own object
    return [node for node in stored_nodes if style_tree.get_name(node.value) == "self"]


@functools.cache
def _list_changed_attributes(source: style_source.Source) -> set[str]:
    """
    List the attributes that some file of the project changes outside of an __init__.
    """
    names: set[str] = set()
    for _, tree in style_source.read_modules(source=source, with_tests=True):
        for function in style_tree.list_nodes(tree):
            started = getattr(function, "name", "") in STARTS
            if not isinstance(function, style_tree.FUNCTIONS) or started:
                continue
            for node in ast.walk(function):
                if isinstance(node, ast.Attribute) and isinstance(node.ctx, ast.Store):
                    names.add(node.attr)

    # expose the names without their objects
    return names


def check_frozen(source: style_source.Source) -> style_source.Places:
    """
    Find data classes that nobody changes and that do not say so with frozen=True.
    """
    changed_names = _list_changed_attributes(source)
    for owner in source.find(ast.ClassDef):
        changed_fields = _list_fields(owner) & changed_names
        for name, node in zip(style_tree.list_decorators(owner), owner.decorator_list):
            words = [word.arg for word in getattr(node, "keywords", [])]
            data = name.split(".")[-1] == "dataclass"
            if data and "frozen" not in words and not changed_fields:
                yield node.lineno, f"nobody changes a {owner.name}, write frozen=True"


def check_plain_classes(source: style_source.Source) -> style_source.Places:
    """
    Find classes that only store the parameters of their __init__.
    """
    for owner in source.find(ast.ClassDef):
        methods = style_tree.list_methods(owner)

        # there must be an __init__ and nothing else
        names = [method.name for method in methods] + style_tree.get_bases(owner)
        if names != ["__init__"] or source.in_tests:
            continue

        # each step must only store a parameter
        steps = style_tree.list_code(methods[0])
        parameters = [part.arg for part in style_tree.list_parameters(methods[0])]
        values = [getattr(step, "value", None) for step in steps]
        stored_names = [style_tree.get_name(value) for value in values]
        if all(name in parameters for name in stored_names):
            yield owner.lineno, f"{owner.name} only holds values, write a data class"


def check_fixed_attributes(source: style_source.Source) -> style_source.Places:
    """
    Find attributes that only __init__ sets and only the class reads.
    """
    for owner, node in _list_fixed(source):
        if node.attr not in _list_used_outside(source=source, owner=owner):
            yield node.lineno, f"only its class reads {node.attr}, write _{node.attr}"


def check_properties(source: style_source.Source) -> style_source.Places:
    """
    Find attributes that only __init__ sets and that others read without a property.
    """
    for owner, node in _list_fixed(source):
        if node.attr in _list_used_outside(source=source, owner=owner):
            yield node.lineno, f"only __init__ sets {node.attr}, give it a property"


def _list_fixed(
    source: style_source.Source,
) -> list[tuple[ast.ClassDef, ast.Attribute]]:
    """
    List the public attributes that nobody changes after the __init__ of their class.
    """
    changed_names = _list_changed_attributes(source)
    fixed_attributes: list[tuple[ast.ClassDef, ast.Attribute]] = []
    owners = source.find(ast.ClassDef)
    bases = set(itertools.chain.from_iterable(map(style_tree.get_bases, owners)))
    for owner in owners:
        # what a derived class reads too does not belong to one class alone
        if owner.name in bases or style_tree.is_test_case(owner):
            continue

        # a property has the name of its method
        methods = {method.name: method for method in style_tree.list_methods(owner)}
        other_names = changed_names | set(methods)
        nodes = _list_stored(methods["__init__"]) if "__init__" in methods else []
        nodes = [node for node in nodes if not node.attr.startswith("_")]
        nodes = [node for node in nodes if node.attr not in other_names]
        fixed_attributes += [(owner, node) for node in nodes]

    # expose each attribute with its class
    return fixed_attributes


def _list_used_outside(source: style_source.Source, owner: ast.ClassDef) -> set[str]:
    """
    List the attributes that the files of the project use outside of a class.
    """
    names: set[str] = set()
    for _, tree in style_source.read_modules(source=source, with_tests=True):
        inside: set[ast.AST] = set()
        for node in style_tree.list_nodes(tree):
            if isinstance(node, ast.ClassDef) and node.name == owner.name:
                inside.update(ast.walk(node))
        nodes = style_tree.list_nodes(tree)
        nodes = [node for node in nodes if isinstance(node, ast.Attribute)]
        nodes = [node for node in nodes if style_tree.get_name(node.value) != "self"]
        names |= {node.attr for node in nodes if node not in inside}

    # expose the names without their objects
    return names


def check_private_use(source: style_source.Source) -> style_source.Places:
    """
    Find private names of an object that are used from outside.
    """
    for node in source.find(ast.Attribute):
        private = node.attr.startswith("_") and not node.attr.endswith("__")
        if not private or node.attr in TUPLE_NAMES:
            continue

        # the object must be the own one or one of the same class
        own = ast.unparse(node.value) in OWN_OBJECTS
        known = _list_private(source=source, node=node)
        if not own and node.attr not in known:
            yield node.lineno, f"{node.attr} belongs to its class alone"


def _list_private(source: style_source.Source, node: ast.AST) -> set[str]:
    """
    List the private names that the class around a node makes, none without a class.
    """
    owner = source.get_class(node)
    if owner is None:
        return set()

    # list the methods, the fields and the attributes
    methods = {method.name for method in style_tree.list_methods(owner)}
    attributes = {part.attr for part in _list_stored(owner)}

    # expose all of them
    return methods | attributes | _list_fields(owner)


def check_super(source: style_source.Source) -> style_source.Places:
    """
    Find an __init__ that forgets the class it comes from.
    """
    for owner in filter(style_tree.get_bases, source.find(ast.ClassDef)):
        for method in style_tree.list_methods(owner):
            called = "super().__init__(" in ast.unparse(method)
            if method.name == "__init__" and not called:
                yield method.lineno, "__init__ without super().__init__()"


def check_shared_values(source: style_source.Source) -> style_source.Places:
    """
    Find lists that all objects of a class would share.
    """
    for node in source.find(ast.Assign, ast.AnnAssign):
        if not isinstance(source.parents[node], ast.ClassDef):
            continue

        # a constant of the class stays as it is
        collected = isinstance(node.value, style_tree.COLLECTIONS)
        shared = collected or style_tree.is_empty_collection(node.value)
        constant = style_tree.UPPER_CASE.fullmatch(style_tree.get_target_name(node))
        if shared and constant is None:
            yield node.lineno, "all objects would share this value, make it in __init__"


def check_constructors(source: style_source.Source) -> style_source.Places:
    """
    Find an __init__ that opens a file or starts something else that can fail.
    """
    for function in source.find(*style_tree.FUNCTIONS):
        if function.name != "__init__":
            continue

        # a raise for a wrong value may stand there
        for node in ast.walk(function):
            name = style_tree.get_called_name(node)
            if FAILING_CALLS.fullmatch(name):
                yield node.lineno, f"{name} can fail, give it a method such as load"


def check_class_order(source: style_source.Source) -> style_source.Places:
    """
    Check the order of the methods, and that no class stands inside another one.
    """
    for owner in source.find(ast.ClassDef):
        methods = style_tree.list_methods(owner)
        for node in owner.body:
            if isinstance(node, ast.ClassDef):
                yield node.lineno, f"{node.name} stands before {owner.name}, not inside"
        private = ""
        for method in methods:
            special = style_tree.SPECIAL_NAME.fullmatch(method.name) is not None
            if method.name.startswith("_") and not special:
                private = method.name
            elif private:
                yield method.lineno, f"{method.name} stands above the private {private}"

        # the setter must follow its property at once
        for index, method in enumerate(methods):
            before = methods[index - 1].name if index > 0 else ""
            if style_tree.is_setter(method) and before != method.name:
                yield method.lineno, f"the setter of {method.name} follows its property"
