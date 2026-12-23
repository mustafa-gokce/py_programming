"""
Connect the rules of docs/STYLE-PYTHON.md with their checks, used by check_style.py.

Every rule has one function in the module of its chapter, the table CHECKS names them.
A function gives the row and the message of each place that breaks its rule.
"""

import os

import format_python
import style_classes
import style_comments
import style_errors
import style_functions
import style_layout
import style_names
import style_projects
import style_source
import style_tests
import style_values

# the function that checks each rule
CHECKS = {
    "P-101": style_layout.check_spaces,
    "P-102": style_layout.check_blank_lines,
    "P-103": style_layout.check_quotes,
    "P-104": style_layout.check_line_length,
    "P-105": style_layout.check_one_statement,
    "P-106": style_layout.check_split_calls,
    "P-202": style_layout.check_file_name,
    "P-203": style_layout.check_module_docstring,
    "P-204": style_layout.check_top_level,
    "P-205": style_layout.check_guard,
    "P-206": style_layout.check_first_line,
    "P-207": style_layout.check_package_file,
    "P-301": style_layout.check_import_form,
    "P-302": style_layout.check_import_order,
    "P-303": style_layout.check_import_origin,
    "P-304": style_layout.check_unused_imports,
    "P-401": style_functions.check_hints,
    "P-402": style_functions.check_variable_hints,
    "P-403": style_functions.check_docstrings,
    "P-404": style_functions.check_docstring_form,
    "P-405": style_functions.check_defaults,
    "P-406": style_functions.check_keywords,
    "P-407": style_functions.check_early_leaving,
    "P-408": style_functions.check_returns,
    "P-409": style_functions.check_globals,
    "P-410": style_functions.check_double_names,
    "P-411": style_functions.check_first_words,
    "P-412": style_functions.check_changed_parameters,
    "P-413": style_functions.check_lost_results,
    "P-414": style_functions.check_function_length,
    "P-415": style_functions.check_requirements,
    "P-501": style_comments.check_comment_form,
    "P-502": style_comments.check_comment_place,
    "P-503": style_comments.check_block_comments,
    "P-504": style_comments.check_comment_words,
    "P-505": style_comments.check_trailing_comments,
    "P-506": style_comments.check_orders,
    "P-507": style_comments.check_constant_comments,
    "P-508": style_comments.check_member_comments,
    "P-509": style_comments.check_results,
    "P-601": style_names.check_name_case,
    "P-602": style_names.check_words,
    "P-603": style_names.check_hidden_names,
    "P-604": style_names.check_constants,
    "P-605": style_names.check_private_names,
    "P-606": style_names.check_questions,
    "P-607": style_names.check_counts,
    "P-608": style_names.check_unchanged_values,
    "P-609": style_names.check_second_meanings,
    "P-610": style_names.check_unused_names,
    "P-611": style_names.check_settings,
    "P-612": style_names.check_keys,
    "P-613": style_names.check_verbs,
    "P-614": style_names.check_fixed_lists,
    "P-701": style_values.check_text_values,
    "P-702": style_values.check_comparisons,
    "P-703": style_values.check_choices,
    "P-704": style_values.check_emptiness,
    "P-705": style_values.check_numbers,
    "P-706": style_values.check_nesting,
    "P-707": style_values.check_lambdas,
    "P-708": style_values.check_indexes,
    "P-709": style_values.check_changes_in_loops,
    "P-710": style_values.check_repeated_lists,
    "P-711": style_values.check_hand_made_loops,
    "P-712": style_values.check_written_forms,
    "P-713": style_values.check_searches,
    "P-801": style_classes.check_attributes,
    "P-802": style_classes.check_private_use,
    "P-803": style_classes.check_super,
    "P-804": style_classes.check_shared_values,
    "P-805": style_classes.check_plain_classes,
    "P-806": style_classes.check_frozen,
    "P-807": style_classes.check_fixed_attributes,
    "P-808": style_classes.check_constructors,
    "P-809": style_classes.check_class_order,
    "P-810": style_classes.check_properties,
    "P-901": style_errors.check_caught_errors,
    "P-902": style_errors.check_silent_errors,
    "P-903": style_errors.check_raised_errors,
    "P-904": style_errors.check_exits,
    "P-905": style_errors.check_encoding,
    "P-906": style_errors.check_closed_files,
    "P-907": style_errors.check_asserts,
    "P-908": style_errors.check_dangerous_calls,
    "P-909": style_errors.check_breakpoints,
    "P-910": style_errors.check_try_blocks,
    "T-101": style_tests.check_test_file,
    "T-102": style_tests.check_test_classes,
    "T-103": style_tests.check_test_names,
    "T-104": style_tests.check_test_calls,
    "T-105": style_tests.check_empty_tests,
    "T-106": style_tests.check_waiting,
    "T-107": style_tests.check_equal_runs,
    "T-109": style_tests.check_test_blocks,
    "T-111": style_tests.check_equal_starts,
    "T-112": style_tests.check_loops_in_tests,
    "T-113": style_tests.check_floats,
    "T-114": style_tests.check_expected_values,
    "T-115": style_tests.check_found_values,
    "T-116": style_tests.check_fixture_docstrings,
    "T-117": style_tests.check_equal_texts,
}

FOLDER_RULES = ("P-201", "P-207", "P-208", "P-209", "T-110")  # about whole folders

# rules that a file without its project cannot follow
PROJECT_RULES = FOLDER_RULES + ("P-202", "P-303", "P-605", "P-610", "P-611", "T-101")

# rules that hold only when a file is finished
FINAL_RULES = (
    "P-203",
    "P-205",
    "P-304",
    "P-403",
    "P-408",
    "P-503",
    "P-509",
    "P-608",
    "P-610",
    "T-105",
)

# the function that repairs each rule, the blank lines come first
FORMATTERS = {
    "P-102": format_python.format_blank_lines,
    "P-101": format_python.format_spaces,
    "P-103": format_python.format_quotes,
}

RULES = tuple(sorted(set(CHECKS) | set(FOLDER_RULES)))  # all rules with the mark (tool)


def fix(root: str, path: str, rules: list[str]) -> None:
    """
    Repair the layout of a file, as far as the rules allow it.
    """
    full_path = os.path.join(root, path)
    with open(full_path, "rb") as file:
        data = file.read()

    # read a broken byte as a sign of its own
    old_text = data.decode("utf-8", "replace")

    # leave a file as it is when Python cannot read it
    readable = format_python.is_same_program(old_text=old_text, new_text=old_text)
    if old_text.encode("utf-8") != data or not readable:
        return

    # repair one rule after the other
    text = old_text
    for rule, formatter in FORMATTERS.items():
        if rule in rules and text.strip():
            text = formatter(text)
    if text != old_text:
        with open(full_path, "w", encoding="utf-8", newline="") as file:
            _ = file.write(text)


def check(root: str, path: str, project: str) -> list[style_source.Finding]:
    """
    Check one file against every rule.
    """
    try:
        source = style_source.read_source(root=root, path=path, project=project)
    except (SyntaxError, UnicodeDecodeError) as error:
        row = getattr(error, "lineno", None) or 1
        message = f"Python cannot read the file: {error}"
        return [style_source.Finding(path=path, row=row, rule="S-002", message=message)]

    # ask one rule after the other
    findings: list[style_source.Finding] = []
    for rule, check_rule in CHECKS.items():
        findings += [
            style_source.Finding(path=path, row=row, rule=rule, message=message)
            for row, message in check_rule(source)
        ]

    # expose the findings
    return findings


def check_folders(root: str) -> list[style_source.Finding]:
    """
    Check the rules about whole folders.
    """
    findings = style_projects.check_projects(root)

    # expose them with the ones of the exercises
    return findings + style_projects.check_exercises(root)
