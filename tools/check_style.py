"""
Check the style of the Python files, the rules are in docs/STYLE-PYTHON.md.

    python tools/check_style.py [--fix] [FILE ...]

Each finding is printed as path:row: rule: message, the exit code is 1 when there is a finding.
With --fix it first repairs what is only layout: the spaces, the blank lines and the quotes.
Without files everything is checked: examples/, case-studies/, solutions/ and tools/.
The table "When a rule starts" in docs/STYLE-PYTHON.md says which programs are older than a rule.
The file style-exceptions.txt lists the places where a lecture has to show what a rule forbids.
"""

import argparse
import os
import re
import sys

import style_python

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

OLDEST_PYTHON = (3, 12)

# folders with one project in each folder below them
PROJECT_FOLDERS = ("examples", "case-studies", "solutions")

EXCEPTIONS_FILE = "style-exceptions.txt"
STYLE_SHEET = "docs/STYLE-PYTHON.md"
STARTS_TITLE = "## When a rule starts"

# columns of its table: from, rules and programs
COLUMN_COUNT = 3

RULE_NUMBER = re.compile(r"[A-Z]-\d{3}")


def list_files(root: str) -> list[str]:
    """
    List the paths of all files that follow the style.
    """
    paths: list[str] = []
    for folder in PROJECT_FOLDERS + ("tools",):
        for base, folders, names in os.walk(os.path.join(root, folder)):
            folders[:] = sorted(name for name in folders if not name.startswith((".", "__pycache__")))
            relative = os.path.relpath(base, root).replace(os.sep, "/")
            paths += [f"{relative}/{name}" for name in sorted(names) if name.endswith(".py")]
    return paths


def read_lines(root: str, path: str) -> list[str]:
    """
    Read the lines of a text file, none when there is no file.
    """
    full_path = os.path.join(root, path)
    if not os.path.exists(full_path):
        return []
    with open(full_path, encoding="utf-8") as file:
        return file.read().split("\n")


def read_exceptions(root: str) -> tuple[list[tuple[str, str]], list[style_python.Finding]]:
    """
    Read the exceptions as pairs of path and rule, and the findings of the file itself.
    """
    exceptions: list[tuple[str, str]] = []
    findings: list[style_python.Finding] = []
    for row, line in enumerate(read_lines(root=root, path=EXCEPTIONS_FILE), start=1):
        if line.strip() == "" or line.startswith("#"):
            continue
        path, rules, reason = (line.split(maxsplit=2) + ["", ""])[:3]
        message = ""
        if reason == "" or not set(rules.split(",")) <= set(style_python.RULES):
            message = 'the line is not "path rule reason", several rules have a comma between them'
        elif not os.path.exists(os.path.join(root, path)):
            message = "the path does not exist"
        if message:
            findings.append(style_python.Finding(path=EXCEPTIONS_FILE, row=row, rule="S-001", message=message))
        else:
            exceptions += [(path, rule) for rule in rules.split(",")]
    return exceptions, findings


def read_starts(root: str) -> tuple[list[tuple[str, str]], list[style_python.Finding]]:
    """
    Read the table of the style sheet that says when a rule starts, in the form of read_exceptions.
    A program in a row is older than the rules of this row and of all rows below it.
    It may be a program that the course writes later.
    """
    exceptions: list[tuple[str, str]] = []
    findings: list[style_python.Finding] = []
    programs: list[str] = []
    known_rules: set[str] = set()
    is_table = False
    for row, line in enumerate(read_lines(root=root, path=STYLE_SHEET), start=1):
        if line.startswith("## "):
            is_table = line == STARTS_TITLE
        if not is_table or not line.startswith("|") or line.startswith(("| From |", "|---")):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        is_complete = len(cells) == COLUMN_COUNT
        rules = RULE_NUMBER.findall(cells[1]) if is_complete else []
        new_programs = re.findall(r"`([^`]+)`", cells[-1])

        # a mistake in the table would switch a rule off without a word
        messages: list[str] = []
        if not is_complete or re.sub(r"`[^`]+`|[, ]", "", cells[-1]):
            messages.append("the row is not | From | Rules | `examples/name`, `case-studies/name` |")
        messages += [f"{rule} is no rule of the tool" for rule in rules if rule not in style_python.RULES]
        messages += [f"{rule} starts twice" for rule in rules if rule in known_rules]
        messages += [f"{path} stands in two rows" for path in new_programs if path in programs]
        messages += [f"{path} is in no folder for programs" for path in new_programs
                     if not path.startswith(tuple(f"{folder}/" for folder in PROJECT_FOLDERS))]
        findings += [style_python.Finding(path=STYLE_SHEET, row=row, rule="S-001", message=message)
                     for message in messages]
        programs += new_programs
        known_rules.update(rules)
        for path in programs:
            exceptions += [(path, rule) for rule in rules]
    return exceptions, findings


def is_excepted(path: str, rule: str, exceptions: list[tuple[str, str]]) -> bool:
    """
    Tell whether an exception for a file or for a folder around it allows to break a rule.
    """
    return any(rule == other_rule and (path + "/").startswith(place.rstrip("/") + "/")
               for place, other_rule in exceptions)


def main() -> int:
    """
    Check the files and print the findings.
    """
    if sys.version_info < OLDEST_PYTHON:
        sys.exit("this tool needs Python 3.12 or newer")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("files", nargs="*", help="files to check, every file without one")
    parser.add_argument("--fix", action="store_true", help="repair the layout first")
    parser.add_argument("--root", default=ROOT, help="folder of the repository (default: the repository of this tool)")
    arguments = parser.parse_args()
    root = os.path.abspath(arguments.root)
    paths = [os.path.relpath(os.path.abspath(path), root).replace(os.sep, "/") for path in arguments.files]
    for path in paths:
        if not os.path.isfile(os.path.join(root, path)) or not path.endswith(".py"):
            parser.error(f"{path} is not a Python file")

    # what is allowed to break a rule
    exceptions, findings = read_exceptions(root)
    older_programs, table_findings = read_starts(root)
    exceptions += older_programs
    findings += table_findings

    # check every file
    paths = paths or list_files(root)
    for path in paths:
        if arguments.fix:
            rules = [rule for rule in style_python.FORMATTERS
                     if not is_excepted(path=path, rule=rule, exceptions=exceptions)]
            style_python.fix(root=root, path=path, rules=rules)
        findings += style_python.check(root=root, path=path)
    if not arguments.files:
        findings += style_python.check_projects(root=root, folders=PROJECT_FOLDERS)
        findings += style_python.check_exercises(root)

    # show the findings
    findings = sorted(finding for finding in set(findings)
                      if not is_excepted(path=finding.path, rule=finding.rule, exceptions=exceptions))
    for finding in findings:
        print(f"{finding.path}:{finding.row}: {finding.rule}: {finding.message}")
    print(f"style: {len(findings)} findings in {len(paths)} files")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
