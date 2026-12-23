# Python Programming: Beginner's Guide

Python from the first program to tests, files, classes and small tools: the code of the course, one commit and one tag for each lecture.

## Get the code

1. Clone it: `git clone https://github.com/mustafa-gokce/py_programming.git`
2. Every lecture with code has a tag. `git checkout L005` shows the code as it is at the end of lecture 5, `git checkout main` brings you back.

## What is where

| Folder | Content |
|---|---|
| `examples/` | small programs, one folder each, independent of each other |
| `case-studies/` | larger programs that grow over several lectures, one folder each |
| `exercises/` | tasks for you: the requirements and the tests, which fail until you have written the program |
| `solutions/` | the same tasks with our programs |
| `docs/` | the style of the Python files |
| `tools/` | scripts that test and check everything |

## Run one program

You need Python 3.12 or newer and nothing else. `python --version` shows what you have. On some systems the command is `python3`.

1. Go into the folder of the program: `cd examples/<name>`
2. Run it: `python <name>.py`
3. Run its tests, when it has some: `python -m unittest`

## Test and check everything

1. Run the tests of every program: `python tools/build.py`
2. Choose another Python: `python tools/build.py --python python3.12`
3. Check the style: `python tools/check_style.py`, and let it repair the layout: `python tools/check_style.py --fix`

GitHub tests every change on Linux with the oldest and the newest Python of the course, and on Windows with the newest one.
The Actions page of the repository shows the results.

## License

0BSD, see [LICENSE](LICENSE). You may use the code for everything, also in commercial programs, without naming the source.
