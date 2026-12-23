"""
Compile the projects in lectures/, case-studies/ and solutions/ and run their tests.

    python tools/build.py [--python PYTHON] [--changed-since COMMIT] [PROJECT ...]

Every Python file is compiled, and the modules that it imports must exist.
Then python -m unittest runs in the folder of the project, when it has tests.
Without projects it checks all, without --python with the Python that runs this script.
With --changed-since it takes only the projects that changed since a commit.
A change in tools/ or .github/ and an unknown commit count as a change of everything.
A warning is an error, and the exit code is 1 when a project fails.
"""

import argparse
import concurrent.futures
import os
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the repository

# folders with one project in each folder below them, an exercise fails until it is solved
PROJECT_FOLDERS = ("lectures", "case-studies", "solutions")

SHARED_PATHS = ("tools/", ".github/")  # a change here changes every project
OLDEST_PYTHON = (3, 12)  # the course needs this version or a newer one
TIME_LIMIT = 300  # seconds, a test that takes longer waits for something
PROJECT_FORM = "for example lectures/NNN_subject"  # what the help says about a project
JOB_COUNT = min(4, os.cpu_count() or 1)  # projects at the same time, others work here too

TEST_COMMAND = ("-m", "unittest")  # behind the name of the Python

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
                known = importlib.util.find_spec(name) is not None
            except ModuleNotFoundError:
                known = False
            if not known:
                sys.exit(f"{path}:{node.lineno}: this Python has no module {name}")
"""


def _list_python_files(project: str) -> list[str]:
    """
    List the Python files of a project, with their paths inside of it.
    """
    paths: list[str] = []
    base = os.path.join(ROOT, project)
    for folder, folders, names in os.walk(base):
        folders[:] = sorted(name for name in folders if name != "__pycache__")
        files = sorted(name for name in names if name.endswith(".py"))
        paths += [os.path.relpath(os.path.join(folder, name), base) for name in files]

    # expose the paths
    return paths


def _list_projects() -> list[str]:
    """
    List the paths of all projects with a program, from the root of the repository.
    """
    projects: list[str] = []
    for folder in PROJECT_FOLDERS:
        base = os.path.join(ROOT, folder)
        names = sorted(os.listdir(base)) if os.path.isdir(base) else []
        paths = [f"{folder}/{name}" for name in names]
        projects += [path for path in paths if _list_python_files(path)]

    # expose the projects
    return projects


def _run_git(*words: str) -> list[str] | None:
    """
    Run git and get the names that it prints, None when it fails.
    """
    command = ["git", "-C", ROOT, *words]

    # git must know what the command names
    result = subprocess.run(command, capture_output=True, check=False)
    if result.returncode != 0:
        return None

    # expose the names
    return result.stdout.decode("utf-8", "replace").split("\0")


def _list_changed(commit: str) -> list[str]:
    """
    List the projects that differ from a commit, with files that are not committed yet.
    """
    projects = _list_projects()

    # the commit must be known
    known = commit and _run_git("cat-file", "-e", commit + "^{commit}") is not None
    if not known:
        return projects

    # list what git knows to be different
    changed_paths = _run_git("diff", "--name-only", "--no-renames", "-z", commit)
    new_paths = _run_git("ls-files", "--others", "--exclude-standard", "-z")
    paths = (changed_paths or []) + (new_paths or [])

    # a change of the tools counts for all
    failed = changed_paths is None or new_paths is None
    if failed or any(path.startswith(SHARED_PATHS) for path in paths):
        return projects

    # find the folders of the changed files
    folders = {"/".join(path.split("/")[:2]) for path in paths}

    # expose their projects
    return [project for project in projects if project in folders]


def _run_step(python: str, words: tuple[str, ...], project: str) -> tuple[bool, str]:
    """
    Run Python in the folder of a project, get whether it worked and what it printed.
    """
    environment = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONDONTWRITEBYTECODE="1")
    try:
        result = subprocess.run(
            [python, "-W", "error", *words],
            cwd=os.path.join(ROOT, project),
            env=environment,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            timeout=TIME_LIMIT,
            check=False,
        )
    except subprocess.TimeoutExpired:
        return False, f"nothing happened for {TIME_LIMIT} seconds\n"

    # a file that nobody closed is only a message for Python, here it is a failure
    output = result.stdout.decode("utf-8", "replace")
    works = result.returncode == 0 and "ResourceWarning" not in output

    # expose both
    return works, output


def _build(python: str, project: str) -> tuple[bool, str]:
    """
    Compile a project and run its tests, get whether it works and what was printed.
    """
    paths = _list_python_files(project)
    words = ("-c", COMPILE_PROGRAM, *paths)
    works, output = _run_step(python=python, words=words, project=project)
    if works and any(os.path.basename(path).startswith("test_") for path in paths):
        works, output = _run_step(python=python, words=TEST_COMMAND, project=project)

    # expose both, the output is shown when a step has failed
    return works, output


def _get_version(python: str) -> tuple[int, int] | None:
    """
    Get the version of a Python, None when it does not run.
    """
    command = [python, "-c", "import sys; print(*sys.version_info[:2])"]
    try:
        result = subprocess.run(command, capture_output=True, text=True, check=True)
    except (OSError, subprocess.CalledProcessError):
        return None

    # convert the two numbers, they are enough to compare versions
    major, minor = result.stdout.split()

    # expose the pair
    return int(major), int(minor)


def _read_arguments() -> argparse.Namespace:
    """
    Read the command line, the chosen projects must exist.
    """
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("projects", nargs="*", metavar="PROJECT", help=PROJECT_FORM)
    parser.add_argument("--python", default=sys.executable, help="such as python3.12")
    parser.add_argument("--changed-since", metavar="COMMIT", help="only what changed")
    parser.add_argument("--jobs", type=int, default=JOB_COUNT, help="at the same time")
    parser.add_argument("--list", action="store_true", help="only show the projects")
    arguments = parser.parse_args()

    # write the projects as they stand in the list
    paths = [os.path.relpath(os.path.abspath(path), ROOT) for path in arguments.projects]
    arguments.projects = [path.replace(os.sep, "/") for path in paths]

    # each project must exist
    unknown_projects = [
        path for path in arguments.projects if path not in _list_projects()
    ]
    if unknown_projects:
        warning_message = f"{unknown_projects[0]} is not a project"
        parser.error(warning_message)

    # expose the arguments
    return arguments


def _choose_projects(arguments: argparse.Namespace) -> list[str]:
    """
    Choose the projects that the command asks for.
    """
    projects = arguments.projects or _list_projects()

    # all of them count without a commit
    if arguments.changed_since is None:
        return projects

    # find the ones that changed
    changed_projects = _list_changed(arguments.changed_since)

    # expose them in the order of the command
    return [project for project in projects if project in changed_projects]


def _build_all(python: str, projects: list[str], job_count: int) -> int:
    """
    Build the projects, show the result of each and get how many have failed.
    """
    failed_count = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=job_count) as pool:
        jobs = [pool.submit(_build, python, project) for project in projects]
        for project, job in zip(projects, jobs):
            works, output = job.result()
            print(f"{'ok    ' if works else 'FAILED'} {project}", flush=True)
            if not works:
                print(output.encode("ascii", "backslashreplace").decode(), flush=True)
                failed_count += 1

    # expose the number
    return failed_count


def main() -> int:
    """
    Check the chosen projects and show the result of each.
    """
    arguments = _read_arguments()

    # there must be something to build
    projects = _choose_projects(arguments)
    if arguments.list or not projects:
        print("\n".join(projects) if projects else "nothing to build")
        return 0

    # find the Python that the command names
    python = shutil.which(arguments.python) or arguments.python

    # it must be new enough
    version = _get_version(python)
    if version is None or version < OLDEST_PYTHON:
        warning_message = f"{arguments.python} is not Python 3.12 or newer, use --python"
        sys.exit(warning_message)

    # check every project
    project_count = len(projects)
    failed_count = _build_all(python=python, projects=projects, job_count=arguments.jobs)
    summary = f"{project_count - failed_count} of {project_count} projects work"
    print(f"Python {version[0]}.{version[1]}: {summary}")

    # expose the exit code for the build server
    return 1 if failed_count else 0


if __name__ == "__main__":
    sys.exit(main())
