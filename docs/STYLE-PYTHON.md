# Python style

How the Python code of this course is written: Python 3.12 or newer and its standard library, nothing else.
`python tools/check_style.py` checks the rules that are marked **(tool)** and prints file, row and rule. It finds the usual mistakes, not every one,
so the code is read too. `--fix` repairs the layout.

A lecture sometimes has to show what a rule forbids. Then `style-exceptions.txt` names the file or folder, the rules and the reason.

## When a rule starts

The course teaches the rules one after the other. A program that is finished before a rule starts does not follow it, and this table says so.
The rows stand in the order of the course. A program in a row is older than the rules of this row and of all rows below it. A program that is in
no row follows every rule. The tool reads this table: rules by their number, programs or single files as `examples/name` with a comma between them.
The table is complete from the start, so it also names programs and files that only some of the lectures have.

| From | Rules that start here | Programs that are older |
|---|---|---|
| L005, the first program | all that are in no other row | |
| L013, values in a text | P-701 | `examples/hello`, `examples/status`, `examples/sleep`, `examples/project`, `examples/paging`, `examples/version` |
| L039, type hints | P-401 | `examples/flight`, `examples/coffee`, `examples/contact`, `examples/laps`, `examples/download`, `examples/power`, `examples/wind`, `examples/heating`, `examples/film`, `examples/kettle`, `examples/vowels`, `examples/confirm`, `examples/asking`, `examples/coin`, `examples/tiles`, `examples/alarm`, `examples/pool` |
| L041, keyword arguments | P-406 | `examples/hike`, `examples/visits` |
| L043, the docstring of a function | P-403 | `examples/order`, `examples/training` |
| L046, own modules and the main guard | P-203, P-204, P-205 | `examples/arithmetic`, `examples/plural` |
| L049, unittest | P-907 | `examples/plural/check.py` |

`examples/plural` is written in L044 and gets its main guard in L046: that lecture takes it out of the table. No other row changes.

## Where we differ from PEP 8

[PEP 8](https://peps.python.org/pep-0008/) is the style guide of Python. We follow it, but differ on purpose in these points:

- Lines have up to 120 columns, not 79, because full names need room.
- A comment in the code is a short line in lower case without a full stop, not a sentence. Sentences stand in docstrings.
- The `"""` of a docstring stand on their own lines, also around one sentence, so that all docstrings look the same.
- `import package` is the only form. PEP 8 also allows `from package import name`, but then a name such as `loads` does not say where it comes from.
- Texts have double quotes. PEP 8 leaves the choice to us.
- Every operator has a space on both sides, `x * 2 - 1`. PEP 8 also allows `x*2 - 1`.

## 1. Layout

- P-101 **(tool)** Four spaces for each block, no tabs. One space around operators and after a comma, none inside brackets, none around `=` in a call.
  A line that goes on inside brackets starts under the first value, or four spaces further when nothing follows the bracket.
- P-102 **(tool)** Two blank lines around a function or a class, one around a method, never more than one inside a function and none after its docstring,
  except before a function inside the function. In a class one blank line follows the docstring; without a docstring the first method follows `class` directly.
  Lines end with LF, without spaces before it.
- P-103 **(tool)** Double quotes: `"text"`. Inside the braces of an f-string single ones: `f"{ages['Ada']}"`. Also single ones when the text itself has
  double quotes: `'say "yes"'`.
- P-104 **(tool)** Lines have up to 120 columns.
- P-105 **(tool)** One statement for each line, no `;`. A long line goes on inside brackets, not after a backslash.
- P-106 **(tool)** When a call does not fit, every value has its own line. When the first value stands on the next line, the last bracket has its own line.

```python
report = write_report(readings=readings,
                      title="Water in March",
                      width=REPORT_WIDTH)
```

## 2. Files

- P-201 **(tool)** Every program has its own folder: `examples/name`, `case-studies/name` or `solutions/name`. The name is short, in lower case, with `_` between words.
  A program uses no file of another one. Every command is typed in this folder: `python name.py`, `python -m unittest`.
- P-202 **(tool)** Files have short names in lower case too. No file and no package has the name of a module of Python, such as `random.py`: it would hide the real one.
- P-203 **(tool)** A file starts with a docstring that says what it is for. A test file needs none.
- P-204 **(tool)** Outside of the functions a file holds only imports, constants, classes and functions, so that another file can import it.
- P-205 **(tool)** A program has a function `main`. It is the last function, and after it the file ends with the two lines below. The second line is
  `sys.exit(main())` when `main` returns an exit code.
- P-206 **(tool)** No `#!` line and no `# coding` line. Python files are UTF-8, and `python name.py` starts them on every system.
- P-207 **(tool)** A folder with modules has an `__init__.py`. It is empty or holds a docstring.
- P-208 **(tool)** `exercises/name` holds the requirements (`TASK.txt`) and the tests of a task for the learner, `solutions/name` the same tests with our code. The exercises
  fail until somebody solves them, so only the solutions are tested.

```python
if __name__ == "__main__":
    main()
```

## 3. Imports

- P-301 **(tool)** `import package`, one on each line. No `from`, no `as`.
- P-302 **(tool)** The imports stand at the top: the standard library, a blank line, the own modules. Both groups are sorted.
- P-303 **(tool)** Only modules that every Python has on every system, so no `tkinter` and no `turtle`, and the modules of the same program. Nothing is installed.
- P-304 **(tool)** No import that nobody uses.

## 4. Functions

- P-401 **(tool)** Every parameter and every result has a type hint, `-> None` when nothing comes back. Python does not check hints, they are for the reader.
- P-402 **(tool)** A variable has no hint. Only an empty list, dictionary or set has one, because it does not show what will be in it:
  `names: list[str] = []`. The same is true for the collections of `collections`, such as an empty `Counter`.
- P-403 **(tool)** Every function and every class has a docstring. Special methods such as `__init__`, the setter of a property and tests need none.
- P-404 **(tool)** A docstring has its `"""` on their own lines and one complete sentence on each line. Lines with more spaces at the start, such as a
  command, are free.
- P-405 **(tool)** No list, dictionary or set as a default value: all calls would share it. Use `None`.
- P-406 **(tool)** A call of an own function or class with two or more values names them: `resize(width=30, height=20)`. The tool does not see methods.
  `print`, `input`, `int`, `len` and `range` take no names.
- P-407 **(tool)** Checks come first and leave the function early. There is no `else` or `elif` after them.
- P-408 **(tool)** A function returns a value at every end or at none.
- P-409 **(tool)** No `global` and no `nonlocal`. A function gets values as parameters and gives its result back.
- P-410 **(tool)** No name is defined twice in one file or class: the second one silently replaces the first.
- P-411 The docstring of a function starts with a verb: `Get ...`, `Add ...`, `Tell whether ...`.

```python
def get_share(total: float, persons: int) -> float:
    """
    Get what one person pays.
    """
    if persons < 1:
        raise ValueError("a share needs at least one person")
    return total / persons
```

## 5. Comments

- P-501 **(tool)** A comment has one line. It is short, starts in lower case and has no full stop. Names keep their capital letter:
  `# Python counts from zero`.
- P-502 **(tool)** It stands at the start of a block or after a blank line, directly above the code it describes.
- P-503 **(tool)** Every block that follows a blank line starts with a comment. The first block needs none, constants and imports need none, and
  the line after a function inside a function needs none.
- P-504 **(tool)** No `TODO`, and no comment that quiets a tool, such as `# noqa`.
- P-505 **(tool)** Behind the code stands a comment only for a constant or for a field of a class.
- P-506 A comment says why, or what the block is for. It does not repeat the line below it.

## 6. Names

- P-601 **(tool)** Functions and variables are `snake_case`, classes `PascalCase`, constants outside of the functions `UPPER_CASE`.
- P-602 **(tool)** Full words: `message`, `index`, `maximum`, never `msg`, `idx`, `max`. No names of one letter but `x`, `y` and `_` for a value
  that nobody needs. In the debugger `n`, `c` and `p` are commands.
- P-603 **(tool)** No variable has the name of a function of Python or of an imported module: not `list`, not `sum`, not `input`.
- P-604 **(tool)** A constant never gets another value.
- P-605 **(tool)** What belongs only to its class or file starts with one `_`, not with two.
- P-606 **(tool)** A function that answers a question starts with `is_` and returns `True` or `False`: `is_empty`. No `has_` and no `can_`.
- P-607 Lists are plural, `names`. A number of things ends in `_count`.

## 7. Values and loops

- P-701 **(tool)** Values come into a text with an f-string: `f"{name} is {age}"`. No `%`, no `format()`, no `+ str(age)`.
- P-702 **(tool)** `None` is compared with `is None`. True and False stand alone: `if is_open`, not `if is_open == True`. Values are compared with `==`.
- P-703 **(tool)** Every part of a condition is complete: `answer == "y" or answer == "Y"`. With `or "Y"` it is always true.
- P-704 **(tool)** `if names:` and `if not names:` ask whether something is in a list, not `len(names) > 0`.
- P-705 A number with a meaning has a name: `if age < MINIMUM_AGE`. A number that explains itself may stand: `month <= 12`.
- P-706 **(tool)** `... if ... else ...` is never nested. A comprehension has one `for` and at most one `if`, more is a loop.
- P-707 **(tool)** A function with a name is written with `def`, not with `lambda`.
- P-708 **(tool)** A loop goes over the items: `for name in names`, or `for index, name in enumerate(names)`. No `range(len(names))`.
- P-709 **(tool)** A loop does not add to or remove from the collection it goes through.
- P-710 **(tool)** No `[[0] * 2] * 2`: it is the same row two times.

## 8. Classes

- P-801 **(tool)** Every attribute gets its first value in `__init__`.
- P-802 **(tool)** A name with `_` at the start is used only inside its class. The `_replace` of a named tuple is no such name.
- P-803 **(tool)** A class that comes from another one calls `super().__init__()` in its `__init__`.
- P-804 **(tool)** No list, dictionary or set directly in a class: all objects would share it. A dataclass has `field(default_factory=list)`.
- P-805 A class that only holds values is a `dataclasses.dataclass`. A class is made when values and functions belong together, not before.

## 9. Errors, files and output

- P-901 **(tool)** `except` names the error that is expected, never `Exception` and never nothing.
- P-902 **(tool)** An error that is ignored, with `pass` or `continue`, has a comment that says why.
- P-903 **(tool)** `raise` has a kind of error that fits and a text: `raise ValueError("the price is negative")`.
- P-904 **(tool)** Only `main` ends the program, with `sys.exit`. No `exit()`, no `quit()`.
- P-905 **(tool)** Text files are opened with `encoding="utf-8"`, because older versions of Python take what the system has.
- P-906 **(tool)** A file is opened with `with`, which also closes it after an error.
- P-907 **(tool)** No `assert` in a program: Python can leave it out. An `if` with `raise` always works.
- P-908 **(tool)** Nothing that runs a text as a program: no `eval`, `exec`, `os.system`, `shell=True` or `pickle.load`.
- P-909 **(tool)** No `breakpoint()` in finished code.
- P-910 A `try` holds only the lines that can fail, and a `break` that follows them. A wrong value in the command is reported with `parser.error`.
  Our programs show every other message with `print`; a tool that other programs use writes it to `sys.stderr`.

## 10. Tests

- T-101 **(tool)** Tests use `unittest`. `test_name.py` tests `name.py` and lies beside it, or in the folder `tests/` with an empty `__init__.py`. The
  command is `python -m unittest`, so no file calls `unittest.main()`.
- T-102 **(tool)** Tests stand in a class `TestName(unittest.TestCase)`.
- T-103 **(tool)** A test starts with `test_`. Another method that nobody calls is a test with a wrong name, and `unittest` skips it without a word.
- T-104 **(tool)** `self.assertEqual(add(first=2, second=3), 5)` shows both values when it fails. For yes or no write
  `self.assertTrue(expr=is_open(hour=9), msg="closed at nine")`. No `assert`: it shows nothing.
- T-105 **(tool)** Every test checks something.
- T-106 **(tool)** A test never waits, neither for time nor for input.
- T-107 A test gives the same result in every run: no date of today, a fixed `random.seed`, and files only in a `tempfile.TemporaryDirectory`.
- T-108 Every change comes with a test that fails without it.

## 11. Commits

- G-101 One commit for one file, or for a module with its test. After every commit all programs work.
- G-102 The first line is `name: What and why`, for example `shelf: Keep the books sorted`. The name is the file without its ending.
