# Python Programming: Beginner's Guide

This repository has the code of the course Python Programming: Beginner's Guide. It goes from a first program to
functions, tests, collections, files, classes and small tools. Every lecture has a tag, so you can see the code as it
is at the end of that lecture. You can also use the programs without the videos.

## Get the code

```
git clone https://github.com/mustafa-gokce/py_programming.git course-code
cd course-code
```

The copy goes into a folder `course-code`, because in the course you make a folder `py_programming` for your own
programs.

You need Git for this: on Ubuntu you install it with `sudo apt install git`, on Windows with the installer from
git-scm.com. Without Git you can download a ZIP file with the newest state from the page of the repository on GitHub,
under the button "Code". The ZIP file has no tags.

## What is where

| Folder | Content |
|---|---|
| `lectures/` | small programs, one folder each, independent of each other |
| `case-studies/` | larger programs that grow over several lectures: a word game, a meter report, a file organiser, a shopping list in the browser |
| `exercises/` | tasks for you: the text of the task and the tests |
| `solutions/` | the same tasks with our programs |
| `docs/` | the style of the Python files |
| `tools/` | scripts that test and check everything |

The number in front of a folder in `lectures/` is the lecture in which the program begins: `052_test_first` begins in
lecture 52. Not every lecture adds code.

## Run one program

You need Python 3.12 or newer, the programs use only its standard library. The videos use Python 3.15. `python --version`
shows what you have. When Ubuntu knows only `python3`, the command `sudo apt install python-is-python3` adds `python`.
On Windows the Python install manager from python.org brings `python`.

The first program stands in `lectures/005_print`:

```
cd lectures/005_print
python hello.py
```

It prints:

```
Hello, Python!
```

Type `cd ../..` to get back to the top folder. A folder with tests runs them with `python -m unittest`:

```
cd lectures/052_test_first
python -m unittest
```

The last lines of the output say that the tests passed. The time can be different on your computer.

```
Ran 6 tests in 0.000s

OK
```

Run a program always in its own folder, because it looks for its files there. The `README.md` of a folder in
`lectures/` or `case-studies/` lists its commands.

## See the code of a lecture

The tag of a lecture is `L` and its number with three digits, for example `L052` for lecture 52. Go back to the top
folder with `cd ../..` first.

```
git checkout L052
git diff L051 L052
git checkout main
```

The first command shows the files as they are at the end of lecture 52. Git then says that you are in a "detached HEAD"
state, which is normal when you look at a tag. The second command shows what lecture 52 changed; press `q` to leave a
long output. The third command brings you back to the newest state.

## Do an exercise

Each folder in `exercises/` has a file `TASK.txt` that says what your program has to do. Copy the folder to a place
outside of the repository, so your files do not get in the way when you change between tags. For example, in the top
folder:

```
cp -r exercises/ride_report ../my_ride_report
cd ../my_ride_report
python -m unittest
```

The tests fail at the start, because the program is still missing. Write it in this folder and run the tests again until
they pass. Our program stands in the folder with the same name in `solutions/`. Yours can look different, it is right
when the tests pass.

## Test and check everything

You only need this when you want to check the whole repository. Type the commands in the top folder.

Compile the programs in `lectures/`, `case-studies/` and `solutions/` and run their tests:

```
python tools/build.py
```

The option `--python` takes another Python, for example `python tools/build.py --python python3.12`.

Check the style of the Python files:

```
python tools/check_style.py
```

`python tools/check_style.py --fix` repairs the layout. The rules stand in `docs/STYLE-PYTHON.md`.

The workflow of the repository runs the tests on Linux with Python 3.12 and 3.15, and on Windows with Python 3.15. It
also checks the style. The Actions page of the repository on GitHub shows the results.

## License

0BSD, see [LICENSE](LICENSE). You may use the code for everything, also in commercial programs, without naming the
source.
