"""
Check the style of the Python files, the rules are in docs/STYLE-PYTHON.md.

    python tools/check_style.py [--fix] [FILE ...]
    python tools/check_style.py --loose [--unfinished] [--lecture 74] FILE ...

Each finding is printed as path:row: rule: message, the exit code is 1 when there is one.
With --fix it first repairs what is only layout: spaces, blank lines and quotes.
Without files it checks lectures/, case-studies/, solutions/, exercises/ and tools/.
The table "When a rule starts" in docs/STYLE-PYTHON.md names the programs that are older.
The file style-exceptions.txt lists the places where a lecture shows what a rule forbids.

With --loose the files belong to no program: a typed step, a wrong version, a text block.
Then a rule about whole programs does not count.
With --unfinished a rule that holds only for a finished file does not count.
With --lecture a rule that starts after this lecture does not count.
With --exceptions the exceptions stand in another file, their paths start in its folder.
"""

import argparse
import itertools
import os
import re
import sys

import style_projects
import style_python
import style_source

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the repository

OLDEST_PYTHON = (3, 12)  # the tool itself uses the syntax of this version

EXCEPTIONS_FILE = "style-exceptions.txt"  # places that may break a rule
STYLE_SHEET = "docs/STYLE-PYTHON.md"  # the rules in words
STARTS_TITLE = "## When a rule starts"  # the heading above the table of the starts
COLUMN_COUNT = 3  # columns of this table: from, rules and programs

RULE_NUMBER = re.compile(r"[A-Z]-\d{3}")  # such as P-101
LECTURE_NUMBER = re.compile(r"L(\d+)\b")  # at the start of a row of the table

HIDDEN_NAMES = (".", "__pycache__")  # how the folders start that hold no program

# pairs of a path and a rule
Exceptions = list[tuple[str, str]]


def _list_files(root: str) -> list[str]:
    """
    List the paths of all files that follow the style, from the root of the repository.
    """
    paths: list[str] = []
    for folder in style_projects.PROJECT_FOLDERS + ("tools",):
        for base, folders, names in os.walk(os.path.join(root, folder)):
            folders[:] = [name for name in folders if not name.startswith(HIDDEN_NAMES)]
            relative = os.path.relpath(base, root).replace(os.sep, "/")
            files = sorted(name for name in names if name.endswith(".py"))
            paths += [f"{relative}/{name}" for name in files]

    # expose the paths
    return sorted(paths)


def _read_lines(path: str) -> list[str]:
    """
    Read the lines of a text file, none when there is no file.
    """
    if not os.path.exists(path):
        return []

    # expose the lines without their ends
    with open(path, encoding="utf-8") as file:
        return file.read().split("\n")


def _read_exceptions(path: str) -> tuple[Exceptions, list[style_source.Finding]]:
    """
    Read the exceptions, and the findings of the file itself.
    """
    exceptions: Exceptions = []
    findings: list[style_source.Finding] = []
    folder, name = os.path.split(path)
    for row, line in enumerate(_read_lines(path), start=1):
        if not line.strip() or line.startswith("#"):
            continue

        # a line must name a path, rules and a reason
        place, rules, reason = (line.split(maxsplit=2) + ["", ""])[:3]
        message = ""
        if not reason or not set(rules.split(",")) <= set(style_python.RULES):
            message = 'the line is not "path rule reason", a comma divides rules'
        elif not os.path.exists(os.path.join(folder, place)):
            message = "the path does not exist"
        if message:
            findings.append(_get_finding(path=name, row=row, message=message))
        else:
            exceptions += [(place, rule) for rule in rules.split(",")]

    # expose both, a wrong line is a finding too
    return exceptions, findings


def _list_idle_exceptions(
    path: str,
    exceptions: Exceptions,
    findings: list[style_source.Finding],
) -> list[style_source.Finding]:
    """
    List the exceptions that hide nothing, a later mistake would go unnoticed there.
    """
    idle_findings: list[style_source.Finding] = []
    lines = _read_lines(path)
    for place, rule in exceptions:
        hidden_findings = [
            finding
            for finding in findings
            if finding.rule == rule
            and _is_excepted(path=finding.path, rule=rule, exceptions=[(place, rule)])
        ]
        if not hidden_findings:
            row = next(
                row
                for row, line in enumerate(lines, start=1)
                if line.startswith(f"{place} ") and rule in line
            )
            message = f"nothing breaks {rule} in {place}, remove the exception"
            finding = _get_finding(path=EXCEPTIONS_FILE, row=row, message=message)
            idle_findings.append(finding)

    # expose the findings of the list itself
    return idle_findings


def _get_finding(path: str, row: int, message: str) -> style_source.Finding:
    """
    Get a finding of the lists themselves.
    """
    return style_source.Finding(path=path, row=row, rule="S-001", message=message)


def _read_table(root: str) -> list[tuple[int, list[str]]]:
    """
    Read the table that says when a rule starts: the number and the cells of each row.
    """
    rows: list[tuple[int, list[str]]] = []
    inside = False
    lines = _read_lines(os.path.join(root, STYLE_SHEET))
    for row, line in enumerate(lines, start=1):
        if line.startswith("## "):
            inside = line == STARTS_TITLE
        if inside and line.startswith("|") and not line.startswith(("| From |", "|---")):
            cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
            rows.append((row, cells))

    # expose the rows without the heading
    return rows


def _read_starts(root: str) -> tuple[Exceptions, list[style_source.Finding]]:
    """
    Read which programs are older than a rule, in the form of _read_exceptions.
    A program is older than the rules of its row and of all rows below it.
    """
    exceptions: Exceptions = []
    findings: list[style_source.Finding] = []
    programs: list[str] = []
    known_rules: list[str] = []
    for row, cells in _read_table(root):
        complete = len(cells) == COLUMN_COUNT
        rules = RULE_NUMBER.findall(cells[1]) if complete else []
        new_programs = re.findall(r"`([^`]+)`", cells[-1])
        messages: list[str] = []
        if not complete or re.sub(r"`[^`]+`|[, ]", "", cells[-1]):
            messages.append("the row is not | From | Rules | `lectures/NNN_subject` |")

        # a mistake in the table would switch a rule off without a word
        messages += _check_starts(rules=rules, known_rules=known_rules)
        messages += _check_programs(paths=new_programs, known_paths=programs)
        findings += [
            _get_finding(path=STYLE_SHEET, row=row, message=message)
            for message in messages
        ]
        programs += new_programs
        known_rules += rules
        exceptions += itertools.product(programs, rules)

    # expose both, a wrong row is a finding too
    return exceptions, findings


def _check_starts(rules: list[str], known_rules: list[str]) -> list[str]:
    """
    Check the rules of a row and get the messages.
    """
    unknown_rules = [rule for rule in rules if not _is_rule(rule)]
    messages = [f"{rule} is no rule of the tool" for rule in unknown_rules]

    # expose them with the ones about double rules
    return messages + [f"{rule} starts twice" for rule in rules if rule in known_rules]


def _is_rule(rule: str) -> bool:
    """
    Get whether the tool checks a rule.
    """
    return rule in style_python.RULES


def _check_programs(paths: list[str], known_paths: list[str]) -> list[str]:
    """
    Check the programs of a row and get the messages.
    """
    folders = tuple(f"{folder}/" for folder in style_projects.PROJECT_FOLDERS)
    double_paths = [path for path in paths if path in known_paths]
    messages = [f"{path} stands in two rows" for path in double_paths]
    wrong_paths = [path for path in paths if not path.startswith(folders)]

    # expose both kinds
    return messages + [f"{path} is in no folder for programs" for path in wrong_paths]


def _list_later_rules(root: str, lecture: int) -> list[str]:
    """
    List the rules that start after a lecture.
    """
    rules: list[str] = []
    for _, cells in _read_table(root):
        start = LECTURE_NUMBER.match(cells[0])
        if start is not None and int(start.group(1)) > lecture:
            rules += RULE_NUMBER.findall("|".join(cells[1:2]))

    # expose the rules
    return rules


def _is_excepted(path: str, rule: str, exceptions: Exceptions) -> bool:
    """
    Get whether an exception for a file or its folder allows to break a rule.
    """
    places = [place.rstrip("/") + "/" for place, other in exceptions if other == rule]

    # expose the answer, an empty place stands for all files
    return "/" in places or f"{path}/".startswith(tuple(places))


def _create_parser() -> argparse.ArgumentParser:
    """
    Create the parser of the command line.
    """
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("files", nargs="*", help="files to check, every file without one")
    parser.add_argument("--fix", action="store_true", help="repair the layout first")
    parser.add_argument("--root", default=ROOT, help="folder of the repository")
    parser.add_argument("--loose", action="store_true", help="the files have no program")
    parser.add_argument("--unfinished", action="store_true", help="the files are steps")
    parser.add_argument("--lecture", type=int, help="lecture of the loose files")
    parser.add_argument("--exceptions", help="another list of exceptions")

    # expose the parser
    return parser


def _list_free_rules(arguments: argparse.Namespace) -> list[str]:
    """
    List the rules that do not count for the chosen files.
    """
    rules: list[str] = []
    if arguments.loose:
        rules += style_python.PROJECT_RULES
    if arguments.unfinished:
        rules += style_python.FINAL_RULES
    if arguments.lecture is not None:
        rules += _list_later_rules(root=arguments.root, lecture=arguments.lecture)

    # expose the rules
    return rules


def _check_files(
    arguments: argparse.Namespace,
    paths: list[str],
    exceptions: Exceptions,
) -> list[style_source.Finding]:
    """
    Repair the files when the command asks for it, then check them.
    """
    findings: list[style_source.Finding] = []
    for path in paths:
        if arguments.fix:
            rules = [
                rule
                for rule in style_python.FORMATTERS
                if not _is_excepted(path=path, rule=rule, exceptions=exceptions)
            ]
            style_python.fix(root=arguments.base, path=path, rules=rules)

        # a loose file has only its own folder
        project = style_source.get_project(path)
        if arguments.loose:
            project = os.path.dirname(path)
        findings += style_python.check(root=arguments.base, path=path, project=project)

    # expose the findings
    return findings


def _read_arguments() -> argparse.Namespace:
    """
    Read the command line, the paths of the files start in the folder of the exceptions.
    """
    parser = _create_parser()
    arguments = parser.parse_args()
    arguments.root = os.path.abspath(arguments.root)
    folder = os.getcwd() if arguments.loose else arguments.root
    table = arguments.exceptions or os.path.join(folder, EXCEPTIONS_FILE)
    arguments.exceptions = os.path.abspath(table)
    arguments.base = os.path.dirname(arguments.exceptions)
    paths = [os.path.abspath(path) for path in arguments.files]

    # each file must be a program
    wrong_paths = [
        path for path in paths if not os.path.isfile(path) or not path.endswith(".py")
    ]
    if wrong_paths:
        warning_message = f"{wrong_paths[0]} is not a Python file"
        parser.error(warning_message)

    # write the paths like the ones of the exceptions
    paths = [os.path.relpath(path, arguments.base) for path in paths]
    arguments.files = [path.replace(os.sep, "/") for path in paths]

    # expose the arguments
    return arguments


def main() -> int:
    """
    Check the files and print the findings.
    """
    if sys.version_info < OLDEST_PYTHON:
        sys.exit("this tool needs Python 3.12 or newer")

    # read the command and what is allowed to break a rule
    arguments = _read_arguments()
    root = arguments.root
    exceptions, findings = _read_exceptions(arguments.exceptions)
    listed_exceptions = list(exceptions)
    older_programs, table_findings = _read_starts(root)
    exceptions += older_programs
    findings += table_findings

    # check every file, and the folders when no file is chosen
    files = arguments.files or _list_files(root)
    findings += _check_files(arguments=arguments, paths=files, exceptions=exceptions)
    if not arguments.files:
        findings += style_python.check_folders(root)
        findings += _list_idle_exceptions(
            path=arguments.exceptions,
            exceptions=listed_exceptions,
            findings=findings,
        )

    # show the findings
    exceptions += [("", rule) for rule in _list_free_rules(arguments)]
    shown_findings = [
        finding
        for finding in sorted(set(findings))
        if not _is_excepted(path=finding.path, rule=finding.rule, exceptions=exceptions)
    ]
    for finding in shown_findings:
        print(f"{finding.path}:{finding.row}: {finding.rule}: {finding.message}")
    print(f"style: {len(shown_findings)} findings in {len(files)} files")

    # expose the exit code for the build server
    return 1 if shown_findings else 0


if __name__ == "__main__":
    sys.exit(main())
