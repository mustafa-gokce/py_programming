"""
Compile the projects in examples/, case-studies/ and solutions/ and run their tests, a warning is an error.

    python tools/build.py [--python PYTHON] [--changed-since COMMIT] [PROJECT ...]

Every Python file is compiled, and every module that it imports must exist in this Python.
Then python -m unittest runs in the folder of the project, when it has tests.
Without projects everything is checked, and without --python with the Python that runs this script.
With --changed-since it takes only the projects that changed since a commit.
A change in tools/ or .github/ and a commit that is not known count as a change of everything.
The exit code is 1 when a project fails.
"""

import argparse
import concurrent.futures
import os
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# folders with one project in each folder below them, the exercises fail until the learner has solved them
PROJECT_FOLDERS = ("examples", "case-studies", "solutions")

# a change here changes every project
SHARED_PATHS = ("tools/", ".github/")

OLDEST_PYTHON = (3, 12)

# a test that takes longer waits for something, in seconds
TIME_LIMIT = 300

# runs in the chosen Python, in the folder of the project and with the files as arguments
COMPILE_PROGRAM = """
import ast, importlib.util, sys
sys.path.insert(0, "")
for path in sys.argv[1:]:
    with open(path, encoding="utf-8") as file:
        text = file.read()
    compile(text, path, "exec", dont_inherit=True)
    for node in ast.walk(ast.parse(text)):
        names = [name.name for name in node.names] if isinstance(node, ast.Import) else []
        if isinstance(node, ast.ImportFrom) and node.level == 0:
            names = [node.module]
        for name in names:
            try:
                is_known = importlib.util.find_spec(name) is not None
            except ModuleNotFoundError:
                is_known = False
            if not is_known:
                sys.exit(f"{path}:{node.lineno}: this Python has no module {name}")
"""


def list_python_files(project: str) -> list[str]:
    """
    List the Python files of a project, with their paths inside of it.
    """
    paths: list[str] = []
    base = os.path.join(ROOT, project)
    for folder, folders, names in os.walk(base):
        folders[:] = sorted(name for name in folders if name != "__pycache__")
        paths += [os.path.relpath(os.path.join(folder, name), base) for name in sorted(names) if name.endswith(".py")]
    return paths


def list_projects() -> list[str]:
    """
    List the paths of all projects.
    """
    projects: list[str] = []
    for folder in PROJECT_FOLDERS:
        base = os.path.join(ROOT, folder)
        names = sorted(os.listdir(base)) if os.path.isdir(base) else []
        projects += [f"{folder}/{name}" for name in names if list_python_files(f"{folder}/{name}")]
    return projects


def run_git(*words: str) -> list[str] | None:
    """
    Get the names that a git command prints, None when it fails.
    """
    result = subprocess.run(["git", "-C", ROOT, *words], capture_output=True, check=False)
    return result.stdout.decode("utf-8", "replace").split("\0") if result.returncode == 0 else None


def list_changed(commit: str) -> list[str]:
    """
    List the projects that differ from a commit, with the files that are not committed yet.
    """
    projects = list_projects()
    if commit == "" or run_git("cat-file", "-e", commit + "^{commit}") is None:
        return projects
    changed = run_git("diff", "--name-only", "--no-renames", "-z", commit)
    created = run_git("ls-files", "--others", "--exclude-standard", "-z")
    if changed is None or created is None or any(path.startswith(SHARED_PATHS) for path in changed + created):
        return projects
    return [project for project in projects if any(path.startswith(project + "/") for path in changed + created)]


def run_step(python: str, words: list[str], project: str) -> tuple[bool, str]:
    """
    Run Python in the folder of a project, get whether it worked and what it printed.
    """
    environment = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONDONTWRITEBYTECODE="1")
    command = [python, "-W", "error", *words]
    try:
        result = subprocess.run(command,
                                cwd=os.path.join(ROOT, project),
                                env=environment,
                                stdin=subprocess.DEVNULL,
                                stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT,
                                timeout=TIME_LIMIT,
                                check=False)
    except subprocess.TimeoutExpired:
        return False, f"nothing happened for {TIME_LIMIT} seconds\n"

    # a file that nobody closed is only a message for Python, not an error
    output = result.stdout.decode("utf-8", "replace")
    return result.returncode == 0 and "ResourceWarning" not in output, output


def build(python: str, project: str) -> tuple[bool, str]:
    """
    Compile a project and run its tests, get whether it works and what was printed.
    """
    paths = list_python_files(project)
    works, output = run_step(python=python, words=["-c", COMPILE_PROGRAM, *paths], project=project)
    if works and any(os.path.basename(path).startswith("test_") for path in paths):
        works, output = run_step(python=python, words=["-m", "unittest"], project=project)
    return works, output


def get_version(python: str) -> tuple[int, int] | None:
    """
    Get the version of a Python, None when it does not run.
    """
    command = [python, "-c", "import sys; print(*sys.version_info[:2])"]
    try:
        words = subprocess.run(command, capture_output=True, text=True, encoding="utf-8", check=True).stdout.split()
    except (OSError, subprocess.CalledProcessError):
        return None
    return int(words[0]), int(words[1])


def main() -> int:
    """
    Check the chosen projects and show the result of each.
    """
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("projects", nargs="*", metavar="PROJECT", help="for example examples/name")
    parser.add_argument("--python", default=sys.executable, help="a command such as python3.12, or its path")
    parser.add_argument("--changed-since", metavar="COMMIT", help="only what changed since this commit")
    parser.add_argument("--jobs", type=int, default=min(4, os.cpu_count() or 1), help="default: %(default)s")
    parser.add_argument("--list", action="store_true", help="only show the chosen projects")
    arguments = parser.parse_args()

    # choose the projects
    all_projects = list_projects()
    projects = [os.path.relpath(os.path.abspath(path), ROOT).replace(os.sep, "/") for path in arguments.projects]
    for project in projects:
        if project not in all_projects:
            parser.error(f"{project} is not a project")
    if arguments.changed_since is not None:
        changed = list_changed(arguments.changed_since)
        projects = [project for project in projects or changed if project in changed]
    elif not projects:
        projects = all_projects
    if arguments.list or not projects:
        print("\n".join(projects) if projects else "nothing to build")
        return 0

    # the course needs Python 3.12, the step above runs with every Python
    python = shutil.which(arguments.python) or arguments.python
    version = get_version(python)
    if version is None or version < OLDEST_PYTHON:
        parser.error(f"{arguments.python} is not Python 3.12 or newer, choose one with --python")

    # check every project
    failed = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=arguments.jobs) as pool:
        results = pool.map(lambda project: build(python=python, project=project), projects)
        for project, (works, output) in zip(projects, results):
            print(f"{'ok    ' if works else 'FAILED'} {project}", flush=True)
            if not works:
                print(output.encode("ascii", "backslashreplace").decode(), flush=True)
                failed += 1
    print(f"Python {version[0]}.{version[1]}: {len(projects) - failed} of {len(projects)} projects work")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
