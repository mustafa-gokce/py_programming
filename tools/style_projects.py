"""
Check the folders of the programs: the rules P-104, P-201, P-207, P-208, P-209 and T-110.
"""

import ast
import filecmp
import itertools
import os
import re

import style_layout
import style_source
import style_tree

LECTURE_FOLDER = "lectures"  # its folders start with the number of a lecture
EXERCISE_FOLDER = "exercises"  # tasks with tests that fail until somebody solves them
SOLUTION_FOLDER = "solutions"  # the same tests with our programs

# folders with one program in each folder below them
PROJECT_FOLDERS = (LECTURE_FOLDER, "case-studies", SOLUTION_FOLDER)

README_FILE = "README.md"  # stands in every folder that a learner opens
BLOCK_MARK = "```"  # first and last line of a block
TASK_FILE = "TASK.txt"  # the text of an exercise

# what a README.md must have, each part with the pattern that finds it
README_PARTS = (
    ("title", r"\A# \S"),
    ("sentence below the title", r"\A# .+\n\n\w.*[.!?](\s|$)"),
    ("part ## Run", r"(?m)^## Run$"),
    ("part ## Output", r"(?ms)^## Run$.*^## Output$"),
)

# the end of the title in the folders of a task and of its solution
TITLE_ENDS = {EXERCISE_FOLDER: ": exercise", SOLUTION_FOLDER: ": solution"}

RUN_PART = re.compile(r"(?ms)^## Run$(.*?)(^## |\Z)")  # the commands of a README.md
STARTED_FILE = re.compile(r"(?m)^ *python (?:-m pdb )?(\w+\.py)\b")  # such as game.py
TEST_COMMAND = "python -m unittest"  # stands there when the folder has tests

# words about another state of the program, a learner sees only this one
OTHER_STATE = re.compile(
    r"(?i)if (the|your) folder holds|(earlier|first|last|finished) (version|program)"
)

PLAN_FILE = "PLAN.txt"  # a project can begin with it alone
TEXT_FILES = (README_FILE, TASK_FILE, PLAN_FILE)  # a learner opens them in the editor
LOST_FILE = (("P-201", "file outside of a project"),)  # what a single file breaks
LONE_MAIN = (("T-110", "main decides alone, a test needs a function"),)  # and a main

LECTURE_NAME = re.compile(r"\d{3}_[a-z][a-z0-9_]{0,20}")  # such as 064_nested_lists
PROJECT_NAME = re.compile(r"[a-z][a-z0-9_]*")  # such as word_game


def check_projects(root: str) -> list[style_source.Finding]:
    """
    Check the folders of all programs.
    """
    findings: list[style_source.Finding] = []
    for folder in PROJECT_FOLDERS + (EXERCISE_FOLDER,):
        base = os.path.join(root, folder)
        names = sorted(os.listdir(base)) if os.path.isdir(base) else []
        findings += _check_texts(root=root, path=folder)
        for name in names:
            path = f"{folder}/{name}"
            messages: list[tuple[str, str]] = []
            if os.path.isdir(os.path.join(base, name)):
                messages += _check_folder(root=root, path=path)
                findings += _check_texts(root=root, path=path)
                findings += _check_mains(root=root, path=path)
            elif name != README_FILE:
                messages += LOST_FILE
            findings += _get_findings(path=path, messages=messages)

    # expose the findings
    return findings


def _get_findings(
    path: str,
    messages: list[tuple[str, str]],
) -> list[style_source.Finding]:
    """
    Get the findings of a whole folder from pairs of a rule and a message.
    """
    return [
        style_source.Finding(path=path, row=0, rule=rule, message=message)
        for rule, message in messages
    ]


def _check_folder(root: str, path: str) -> list[tuple[str, str]]:
    """
    Check the folder of one program and get pairs of a rule and a message.
    """
    folder, name = path.split("/")
    messages = [("P-209", text) for text in _check_readme(root=root, path=path)]
    if folder == LECTURE_FOLDER and not LECTURE_NAME.fullmatch(name):
        messages.append(("P-201", "folder name is not NNN_subject"))
    elif folder != LECTURE_FOLDER and not PROJECT_NAME.fullmatch(name):
        messages.append(("P-201", "folder name is not in lower case"))

    # an exercise has tests for a module that the learner writes
    modules = style_source.list_modules(root=root, project=path)
    planned = os.path.isfile(os.path.join(root, path, PLAN_FILE))
    if folder != EXERCISE_FOLDER and not modules and not planned:
        messages.append(("P-201", "project without a Python file"))

    # python -m unittest and import find only what stands in a package
    packages = {module.rpartition(".")[0] for module in modules} - {""}
    messages += [
        ("P-207", f"the folder {package} has no __init__.py")
        for package in sorted(packages - set(modules))
    ]

    # a program must bring its tests
    names = [module.split(".")[-1] for module in modules]
    if modules and not any(name.startswith("test_") for name in names):
        messages.append(("T-110", "program without a test"))

    # expose the messages
    return messages


def _check_mains(root: str, path: str) -> list[style_source.Finding]:
    """
    Check that no main of a folder decides alone.
    """
    findings: list[style_source.Finding] = []
    for module in style_source.list_modules(root=root, project=path):
        place = f"{path}/{module.replace('.', '/')}.py"
        if _is_untestable(os.path.join(root, place)):
            findings += _get_findings(path=place, messages=LONE_MAIN)

    # expose the findings
    return findings


def _is_untestable(path: str) -> bool:
    """
    Get whether main chooses between answers, a test needs a function that does it.
    """
    if os.path.basename(path).startswith("test_") or not os.path.isfile(path):
        return False

    # a test can call a main with parameters, such as main(["add", "tea"])
    tree = style_source.read_tree(path)
    mains = [node for node in tree.body if getattr(node, "name", "") == "main"]
    mains = [node for node in mains if not style_tree.list_parameters(node)]

    # a match and an else give several answers, a word chosen with if ... else is none
    nodes = itertools.chain.from_iterable(map(ast.walk, mains))
    choices = [node for node in nodes if isinstance(node, (ast.If, ast.Match))]

    # expose the answer
    return any(getattr(node, "orelse", True) for node in choices)


def _check_texts(root: str, path: str) -> list[style_source.Finding]:
    """
    Check the length of the lines in the texts of a folder.
    """
    findings: list[style_source.Finding] = []
    for name in TEXT_FILES:
        full_path = os.path.join(root, path, name)
        if not os.path.isfile(full_path):
            continue

        # leave out the output in the blocks, the program decides about its length
        with open(full_path, encoding="utf-8") as file:
            lines = file.read().split("\n")
        for row, message in _list_long_lines(lines):
            place = f"{path}/{name}"
            finding = style_source.Finding(
                path=place,
                row=row,
                rule="P-104",
                message=message,
            )
            findings.append(finding)

    # expose the findings
    return findings


def _list_long_lines(lines: list[str]) -> list[tuple[int, str]]:
    """
    List the rows of a text that are too long, outside of its blocks and tables.
    """
    messages: list[tuple[int, str]] = []
    inside = False
    for row, line in enumerate(lines, start=1):
        if line.startswith(BLOCK_MARK):
            inside = not inside
        elif not inside and not line.startswith("|"):
            messages += style_layout.list_long_line(row=row, line=line)

    # expose the rows with their messages
    return messages


def _check_readme(root: str, path: str) -> list[str]:
    """
    Check the README.md of a folder and get what is missing.
    """
    full_path = os.path.join(root, path, README_FILE)
    if not os.path.isfile(full_path):
        return [f"folder without {README_FILE}"]

    # look for the parts in their order
    with open(full_path, encoding="utf-8") as file:
        text = file.read()
    missing_parts = [
        name for name, pattern in README_PARTS if not re.search(pattern, text)
    ]
    messages = [f"{README_FILE} has no {name}" for name in missing_parts]

    # a task and its solution must have the same kind of title
    title_end = TITLE_ENDS.get(path.split("/")[0], "")
    if not text.partition("\n")[0].endswith(title_end):
        messages.append(f'the title of {README_FILE} does not end with "{title_end}"')

    # the commands must work in this folder
    messages += _check_commands(folder=os.path.join(root, path), text=text)

    # expose the messages with the ones about the blocks
    return messages + _check_blocks(text.split("\n"))


def _check_commands(folder: str, text: str) -> list[str]:
    """
    Check that a README.md fits to the files that stand beside it.
    """
    found = RUN_PART.search(text)
    commands = found[1] if found is not None else ""
    messages = [
        f"{README_FILE} starts {name}, which is not there"
        for name in STARTED_FILE.findall(commands)
        if not os.path.isfile(os.path.join(folder, name))
    ]

    # the command for the tests needs tests, and tests need the command
    modules = style_source.list_modules(root=folder, project="")
    tested = any(name.split(".")[-1].startswith("test_") for name in modules)
    if tested and TEST_COMMAND not in commands:
        messages.append(f"{README_FILE} does not say {TEST_COMMAND}")
    elif not tested and TEST_COMMAND in commands:
        messages.append(f"{README_FILE} says {TEST_COMMAND}, but there is no test")

    # every state of a program has a text of its own
    if OTHER_STATE.search(text):
        messages.append(f"{README_FILE} tells of another state of the program")

    # expose the messages
    return messages


def _check_blocks(lines: list[str]) -> list[str]:
    """
    Check that a blank line stands above and below every block with commands or output.
    """
    messages: list[str] = []
    inside = False
    for above, line, below in zip([""] + lines, lines, lines[1:] + [""]):
        if not line.startswith(BLOCK_MARK):
            continue

        # the first mark needs a blank line above, the second one below
        if below if inside else above:
            messages.append(f"{README_FILE} has a block without a blank line beside it")
        inside = not inside

    # expose the messages
    return messages


def check_exercises(root: str) -> list[style_source.Finding]:
    """
    Check that the solution of every exercise has the same files, so that its tests ran.
    """
    findings: list[style_source.Finding] = []
    base = os.path.join(root, EXERCISE_FOLDER)
    for folder, folders, names in os.walk(base):
        folders[:] = sorted(name for name in folders if name != "__pycache__")
        for name in sorted(name for name in names if name.endswith(".py")):
            path = os.path.join(folder, name)
            place = os.path.relpath(path, base).replace(os.sep, "/")
            solution = os.path.join(root, SOLUTION_FOLDER, place)
            same = os.path.isfile(solution) and filecmp.cmp(path, solution, shallow=False)
            messages = [("P-208", f"{SOLUTION_FOLDER}/ has not the same file")]
            findings += _get_findings(
                path=f"{EXERCISE_FOLDER}/{place}",
                messages=[] if same else messages,
            )

    # expose the findings
    return findings
