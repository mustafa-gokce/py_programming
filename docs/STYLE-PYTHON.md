# Python style

How the Python code of this course is written: Python 3.12 or newer and its standard library, nothing else.
`python tools/check_style.py` checks the rules that are marked **(tool)** and prints file, row and rule.
It finds the usual mistakes, not every one, so the code is read too. `--fix` repairs the layout.

A lecture sometimes has to show what a rule forbids. Then `style-exceptions.txt` names the file or folder, the
rules and the reason. A line that no program needs is a finding too, because it would hide the next mistake.

## When a rule starts

The course teaches the rules one after the other. A program that is finished before a rule starts does not
follow it, and this table says so. The rows stand in the order of the course. A program in a row is older than
the rules of this row and of all rows below it. A program that is in no row follows every rule. The tool reads
this table: rules by their number, programs or single files as `lectures/NNN_subject` with a comma between them.
The table is complete from the start, so it also names programs that only some of the lectures have.

| From | Rules that start here | Programs that are older |
|---|---|---|
| L005, the first program | all that are in no other row | |
| L013, values in a text | P-701 | `lectures/005_print`, `lectures/006_comments`, `lectures/008_numbers`, `lectures/010_assignment`, `lectures/011_integer_division`, `lectures/012_strings` |
| L017, constants and names | P-507, P-607, P-608, P-705, P-712 | `lectures/013_f_strings`, `lectures/014_number_formats`, `lectures/015_user_input`, `lectures/016_text_to_number` |
| L039, type hints | P-401 | `lectures/018_arithmetic_exercise`, `lectures/019_comparisons`, `lectures/022_elif_branch`, `lectures/023_logical_operators`, `lectures/025_conditions_exercise`, `lectures/026_while_loop`, `lectures/029_loop_over_string`, `lectures/030_break_statement`, `lectures/031_input_validation`, `lectures/032_random_module`, `lectures/033_nested_loops`, `lectures/035_functions`, `lectures/037_return_values` |
| L041, keyword arguments | P-406 | `lectures/039_type_hints`, `lectures/040_variable_scope` |
| L043, the docstring and the blocks of a function | P-403, P-415, P-509 | `lectures/041_default_values`, `lectures/027_for_loop` |
| L046, own modules and the main guard | P-203, P-204, P-205 | `lectures/034_loops_exercise` |
| L049, unittest | P-907, T-110 | `lectures/044_modules/check.py` |
| L057, empty lists | P-704 | |
| L063, tuples | P-614 | `lectures/054_lists`, `lectures/060_list_references`, `lectures/061_mutable_defaults` |
| L095, saved fields | P-612 | `lectures/071_dictionaries`, `lectures/076_list_of_dictionaries` |
| L102, the docstring of a class | T-116 | `lectures/044_modules`, `lectures/052_test_first`, `lectures/053_boundary_values`, `lectures/057_list_parameters`, `lectures/064_nested_lists`, `lectures/065_lists_exercise`, `lectures/066_string_slices`, `lectures/067_string_methods`, `lectures/068_split_and_join`, `lectures/069_column_alignment`, `lectures/070_strings_exercise`, `lectures/073_dictionary_counts`, `lectures/077_dictionaries_exercise`, `lectures/078_debugging_strategy`, `lectures/089_text_files`, `case-studies/word_game`, `solutions/colour_code_game` |
| L106, comprehensions | P-711 | |
| L130, names with _ | P-605 | `lectures/095_json_files/settings.py`, `lectures/102_data_classes`, `lectures/117_folder_listing`, `lectures/119_file_operations`, `case-studies/meter_report`, `case-studies/file_organiser`, `solutions/ride_report`, `solutions/photo_renamer` |
| L135, setUp | T-111 | |
| L155, any, all and round | P-713, T-113 | |
| L159, properties | P-810 | `lectures/128_classes`, `case-studies/shopping_list`, `solutions/web_poll` |

## Where we differ from PEP 8

[PEP 8](https://peps.python.org/pep-0008/) is the style guide of Python. We follow it, but differ on purpose in
these points:

- Lines have up to 90 columns, not 79, because full names need room.
- A comment in the code is a short line in lower case without a full stop, not a sentence. Sentences stand in
  docstrings.
- The `"""` of a docstring stand on their own lines, also around one sentence, so that all docstrings look the same.
- `import package` is the only form. PEP 8 also allows `from package import name`, but then a name such as `loads`
  does not say where it comes from.
- Texts have double quotes. PEP 8 leaves the choice to us.
- Every operator has a space on both sides, `x * 2 - 1`. PEP 8 also allows `x*2 - 1`.

## What Python has in the place of const

Python cannot protect a value. A value that stays is therefore a constant in UPPER_CASE at the top of the file
(P-608), and the tool refuses a second value (P-604). A fixed list is a tuple (P-614). A parameter keeps its value
(P-412), and a variable keeps its meaning (P-609). Data that is only read is frozen (P-806), and an attribute that
only `__init__` sets is a name with `_` and a property without a setter (P-810). `typing.Final` is not used: it needs
an import and a hint, and Python does not check it either.

## 1. Layout

- P-101 **(tool)** Four spaces for each block, no tabs. One space around operators and after a comma, none inside
  brackets, none around `=` in a call. A line that goes on inside brackets starts under the first value, or four
  spaces further when nothing follows the bracket.
- P-102 **(tool)** Two blank lines around a function or a class, one around a method, never more than one inside a
  function and none after its docstring, except before a function inside the function. In a class one blank line
  follows the docstring; without a docstring the first method follows `class` directly. Lines end with LF, without
  spaces before it.
- P-103 **(tool)** Double quotes: `"text"`. Inside the braces of an f-string single ones: `f"{ages['Ada']}"`. Also
  single ones when the text itself has double quotes: `'say "yes"'`.
- P-104 **(tool)** Lines have up to 90 columns, code, comments and docstrings. So do the texts that a learner opens in
  the editor: `README.md`, `TASK.txt` and `PLAN.txt`, without their blocks with output and their tables.
- P-105 **(tool)** One statement for each line, no `;`, and one variable: not `x = y = 0` and not `x, y = 0, 0`. A
  long line goes on inside brackets, not after a backslash.
- P-106 **(tool)** When a call does not fit, every value has its own line. When the first value stands on the next
  line, the last bracket has its own line.

```python
report = write_report(
    readings=readings,
    title="Water in March",
    width=REPORT_WIDTH,
)
```

## 2. Files

- P-201 **(tool)** Every program has its own folder: `lectures/NNN_subject`, `case-studies/name` or `solutions/name`.
  NNN is the number of the lecture in which the folder begins, the subject has one to three words in lower case with
  `_` between them. A project can begin with its `PLAN.txt` alone. A program uses no file of another one. Every
  command is typed in this folder: `python name.py`, `python -m unittest`.
- P-202 **(tool)** Files have short names in lower case too. No file and no package has the name of a module of
  Python, such as `random.py`: it would hide the real one.
- P-203 **(tool)** A file starts with a docstring that says what it is for, a test file too:
  `Test the water tank with small amounts.`
- P-204 **(tool)** Outside of the functions a file holds only imports, constants, classes and functions, so that
  another file can import it.
- P-205 **(tool)** A program has a function `main`. It is the last function, and after it the file ends with the two
  lines below. The second line is `sys.exit(main())` when `main` returns an exit code.
- P-206 **(tool)** No `#!` line and no `# coding` line. Python files are UTF-8, and `python name.py` starts them on
  every system.
- P-207 **(tool)** A folder with modules has an `__init__.py`. It is empty or holds a docstring.
- P-208 **(tool)** `exercises/name` holds the requirements (`TASK.txt`) and the tests of a task for the learner,
  `solutions/name` the same tests with our code. The exercises fail until somebody solves them, so only the solutions
  are tested.
- P-209 **(tool)** Every folder has a small `README.md`, also in `exercises/` and `solutions/`: a title, a sentence
  that says what the program shows, `## Run` with the commands and `## Output` with what appears. It fits the state of
  the folder: every command works, `python -m unittest` stands there when the folder has tests, and no word tells of
  another version. The first sentence ends on its line, and a blank line stands above and below each block. The title
  of a task ends with `: exercise`, the one of its solution with `: solution`.

```python
if __name__ == "__main__":
    main()
```

## 3. Imports

- P-301 **(tool)** `import package`, one on each line. No `from`, no `as`.
- P-302 **(tool)** The imports stand at the top: the standard library, a blank line, the own modules. Both groups are
  sorted.
- P-303 **(tool)** Only modules that every Python has on every system, so no `tkinter` and no `turtle`, and the
  modules of the same program. Nothing is installed.
- P-304 **(tool)** No import that nobody uses.

## 4. Functions

- P-401 **(tool)** Every parameter and every result has a type hint, `-> None` when nothing comes back. Python does
  not check hints, they are for the reader.
- P-402 **(tool)** A variable has no hint. Only an empty list, dictionary or set has one, because it does not show
  what will be in it: `names: list[str] = []`. The same is true for the collections of `collections`, such as an empty
  `Counter`.
- P-403 **(tool)** Every function, every method and every class has a docstring, also `__init__`, `__str__`, a
  property, its setter and a helper in a test. Only the tests themselves, `setUp` and `tearDown` have none, their name
  is the sentence. The docstring of a class says what the object is, not what it does.
  Right: `Shopping list that is kept in a file.` Wrong: `Hold the items of the list.`
- P-404 **(tool)** A docstring has its `"""` on their own lines and one complete sentence on each line. A function or
  a class has no lists, no empty lines and nothing like `:param`. Only the docstring of a file may show commands, with
  more spaces at the start.
- P-405 **(tool)** No list, dictionary or set as a default value: all calls would share it. Use `None`.
- P-406 **(tool)** A call of an own function or class with two or more values names them: `resize(width=30, height=20)`.
  The tool does not see methods. `print`, `input`, `int`, `len` and `range` take no names.
- P-407 **(tool)** Checks come first and leave the function early. There is no `else` or `elif` after them, and no
  `else` that only refuses. A collection is checked before the loop over it, not below, and every check stands above
  the step that changes a file or a folder: first `if target.exists()`, then `mkdir`.
- P-408 **(tool)** A function returns a value at every end or at none.
- P-409 **(tool)** No `global` and no `nonlocal`. A function gets values as parameters and gives its result back.
- P-410 **(tool)** No name is defined twice in one file or class: the second one silently replaces the first.
- P-411 **(tool)** The docstring of a function, a method or a property starts with a verb: `Get ...`, `Add ...`,
  `Get whether ...`. Not `Returns ...`, not `Total of ...`, not `Getter for ...`. The verbs stand in
  `tools/style_functions.py`.
- P-412 **(tool)** A parameter keeps its value, also when it is counted up or down. A new value gets a name of its own.
  Right: `rest = cents` and `rest -= coin`. Wrong: `cents -= coin`.
- P-413 **(tool)** The result of an own function or method is always used. When nobody needs it, the line says so under
  a comment: `_ = play(secret)`. Right: `# play one game, its number of guesses is not kept`.
- P-414 **(tool)** A function has at most 40 rows, from `def` to its end, so that it fits on one screen. `main` too.
- P-415 **(tool)** Every requirement is a block of its own: a comment that says what must be true, the value when it
  needs one, the `if` that leaves. Two parameters are two requirements: first the court must exist, then the hour. Only
  the first one may lean on the docstring. After it comes a blank line.

```python
def get_share(total: float, person_count: int) -> float:
    """
    Get what one person pays.
    """
    if total < 0:
        raise ValueError("the total is negative")

    # there must be somebody who pays
    if person_count < 1:
        raise ValueError("a share needs at least one person")

    # expose the share
    return total / person_count
```

## 5. Comments

- P-501 **(tool)** A comment has one line. It is short, starts in lower case and has no full stop. Names keep their
  capital letter: `# Python counts from zero`.
- P-502 **(tool)** It stands at the start of a block or after a blank line, directly above the code it describes, also
  above an `if` and not inside it. Above a class stands none, its docstring says what it is.
- P-503 **(tool)** Every block that follows a blank line starts with a comment. The first block needs none, constants
  and imports need none, and the line after a function inside a function needs none.
- P-504 **(tool)** No `TODO`, `FIXME` or `HACK`, no number of an issue, no old code in a comment, no second sentence, no
  history such as `now` or `no longer`, and no comment that quiets a tool, such as `# noqa`. `# NOTE:` stands only
  before a real trap.
- P-505 **(tool)** Behind the code stands a comment only for a constant, for a field of a class and for an attribute in
  `__init__` or `setUp`.
- P-506 **(tool)** A comment first says what the block does or demands, a reason may follow after a comma:
  `# remove the closed stop, a missing value would be an error`. The words are always the same. A check says what must be
  true, or shortly what is looked at: `# name must not be empty`, `# check the name`, never `# check if`. A step is an
  order: `# create the list`, `# iterate over the orders`, `# do not proceed further`, `# notify the user`,
  `# warn the user`. The result has `# expose the months`. The tool finds `check if`, `now we` and a result without an
  order.
- P-507 **(tool)** Every constant has a comment behind it: the unit, or what the value is for.
  `LAP_LENGTH = 4  # kilometres`. It stands above the constant only when the value has several rows or the line would be
  longer than 90 columns. Tests follow this rule too.
- P-508 **(tool)** Every field of a class, every attribute in `__init__` and in the `setUp` of a test has such a comment
  too: `price: float  # euros for one ticket`.
- P-509 **(tool)** The result of a function stands in a last block of its own: a blank line, a comment, the `return`.
  Only a body of one statement has none. The exit code of `main` is no result.
  Wrong: `level += litres` and `return level` in one block.

## 6. Names

- P-601 **(tool)** Functions and variables are `snake_case`, classes `PascalCase`, constants outside of the functions
  `UPPER_CASE`.
- P-602 **(tool)** Full words: `message`, `index`, `maximum`, `kilometres`, never `msg`, `idx`, `max`, `km`. No names of
  one letter but `x`, `y` and `_` for a value that nobody needs. In the debugger `n`, `c` and `p` are commands. A limit
  begins with `MINIMUM_` or `MAXIMUM_` and says of what it is one: `MAXIMUM_LENGTH`, not `LONGEST` and not
  `LONGEST_NAME`.
- P-603 **(tool)** No variable has the name of a function of Python or of an imported module: not `list`, not `sum`,
  not `input`.
- P-604 **(tool)** A constant never gets another value.
- P-605 **(tool)** What belongs only to its class or file starts with one `_`, not with two: a function that no other
  file of the program uses is `_get_litres`, a method that only its class calls is `_save`. A test counts as another
  file, and `main` has no `_`.
- P-606 **(tool)** A function that answers a question starts with `is_` and returns `True` or `False`: `is_empty`. No
  `has_` and no `can_`. A variable, a parameter or an attribute has none of them, it is an adjective or a participle:
  `open`, `connected`, `window_open`. Wrong: `is_window_open = ...`, `open_flag = ...`. Nothing else has such a name: a
  number is `used_units` and not `used`, a moment is `change_time` and not `changed`, an object is `small_battery` and
  not `small`, a time is `fastest_time` and not `fastest`, and one of several concerts is `first_concert`, not `first`.
- P-607 **(tool)** A number of things ends in `_count`: `file_count`, not `number_of_files`, and also a limit:
  `MAXIMUM_GUESS_COUNT`. Lists are plural: `names`, not `name_list`. The name says what is in the list: `today_orders`,
  not `today`, `letters_left`, not `left`, `chosen_concerts`, not `chosen`, and `concerts_by_price`, not `by_price`.
- P-608 **(tool)** A value that is written in the code and never changes is a constant at the top of the file: a
  number, a text, a list, a date, the values that a loop goes over, the text in the place of a missing value, the name of
  a file (`folder / REPORT_NAME`), a mark that stands at two places of a table, and a sentence that stands two times in
  a page, such as its title and its heading. A constant that follows from others is calculated:
  `WEEK_LENGTH = 7 * DAY_LENGTH  # hours`, not `168`.
- P-609 **(tool)** A variable has one meaning. It gets a second value only in a loop, in a branch or from its old value:
  `name = name.lower()`.
- P-610 **(tool)** Nothing stands there unused: no variable, no parameter, no constant, no function, no method. A value
  that nobody needs is `_`. A use inside something that is unused itself does not count.
- P-611 **(tool)** When more than one module of a case study or a solution has constants, all of them stand in
  `settings.py`: files, limits, addresses, days. The names of a format (P-612) stay in the module that writes it.
- P-612 **(tool)** A key of a saved or sent field and the path of a request are constants when they stand at two places:
  `NAME_KEY = "name"  # field of a chore in the file`, `ADD_ROUTE = "/add"  # request that adds an item`. A mark that is
  written and compared is one too: `MARK_RIGHT = "+"  # right letter at its place`. So are the path of the first page and
  the name of a header, when they stand at two places: `PAGE_ROUTE = "/"  # request for the page`.
- P-613 **(tool)** One verb for one kind of work: `send`, `create`, `remove`, `take`, `clean_up`, `maintain`,
  `process`. Not `transmit`, `make`, `do`, `update`, `handle`. A search names its key: `get_order_with_number`, not
  `get_order_by_number`. What a function gives is `get_...`, also when it has to search: `get_missing`. The docstring
  and the name begin with the same verb: what begins with `Get the report ...` is `get_report`, not `report` and not
  `keep_...`, and `load_votes` begins with `Load the votes ...`, not with `Get` or `Read`.
  `_find_...` is only for a search inside its own file. A time says which one it is, with its unit:
  `RETRY_PERIOD_SECONDS`, not `RETRY_TIME`.
- P-614 **(tool)** A fixed list is a tuple: `TEAM = ("Ada", "Ben")  # in the order of their turns`. A function that gets
  it says `tuple[str, ...]`, a tuple of any length.

## 7. Values and loops

- P-701 **(tool)** Values come into a text with an f-string: `f"{name} is {age}"`. No `%`, no `format()`, no `+ str(age)`.
- P-702 **(tool)** `None` is compared with `is None`. True and False stand alone: `if connected`, not
  `if connected == True`. Values are compared with `==`.
- P-703 **(tool)** Every part of a condition is complete: `answer == "y" or answer == "Y"`. With `or "Y"` it is always
  true.
- P-704 **(tool)** `if names:` and `if not names:` ask whether something is in a list, a dictionary or a text, not
  `len(names) > 0` and not `name == ""`. A number is compared: `if count % 2 == 1:`, not `if count % 2:`.
- P-705 **(tool)** A number has a name: `if age < MINIMUM_AGE`, `time.sleep(RETRY_PERIOD_SECONDS)`,
  `random.seed(SEED)`. Only 0, 1 and 2 may stand. The places in a text or a list may stand under a comment that names
  them: `date[5:7]` below `# take the date 2027-05-14 apart`. `len(row) != 3` may stand too, because it asks for the
  form of a row, and so may the values of an example call in `main`: `resize(width=30, height=20)`. The start and the end
  of a text are not cut off to compare them: `name.endswith(".txt")`, not `name[-4:] == ".txt"`.
- P-706 **(tool)** `... if ... else ...` is never nested. A comprehension has one `for` and at most one `if`, more is a
  loop.
- P-707 **(tool)** A function with a name is written with `def`, not with `lambda`.
- P-708 **(tool)** A loop goes over the items: `for name in names`, or `for index, name in enumerate(names)`. No
  `range(len(names))`.
- P-709 **(tool)** A loop does not add to or remove from the collection it goes through.
- P-710 **(tool)** No `[[0] * 2] * 2`: it is the same row two times.
- P-711 **(tool)** A loop that only fills a list is a comprehension, a loop that only adds up is `sum`:
  `names = [chore.name for chore in chores]`. A loop does one thing: the sum stands beside it, `sum(totals.values())`.
- P-712 **(tool)** A number is written without `_`, hexadecimal letters are capitals: `1000000`, `0x1F`. `... if ... else`
  only chooses a value, it does no work. It is `total += price`, not `total = total + price`, and `min(price, limit)`, not
  `price if price < limit else limit`.
- P-713 **(tool)** A loop that only searches is `any` or `all`: `any(price > limit for price in prices)`.

## 8. Classes

- P-801 **(tool)** Every attribute gets its first value in `__init__`.
- P-802 **(tool)** A name with `_` at the start is used only inside its class. The `_replace` of a named tuple is no such
  name.
- P-803 **(tool)** A class that comes from another one calls `super().__init__()` in its `__init__`.
- P-804 **(tool)** No list, dictionary or set directly in a class: all objects would share it. A dataclass has
  `field(default_factory=list)`.
- P-805 **(tool)** A class that only holds values is a `dataclasses.dataclass`. From then on it also stands in the place
  of a dictionary whose keys are always the same. A class is made when values and functions belong together, not before.
- P-806 **(tool)** A data class whose objects never change says so: `@dataclasses.dataclass(frozen=True)`.
- P-807 **(tool)** An attribute that only `__init__` sets and only its class reads starts with one `_`: `self._path`. A
  class with derived classes is free, because they read its attributes too.
- P-808 **(tool)** `__init__` opens no file and starts nothing else that can fail. This work has a method of its own:
  `shopping_list = ShoppingList(path)`, then `shopping_list.load()`. A wrong value may be refused there with a
  `ValueError`, then no object is made.
- P-809 **(tool)** The order in a class: `__init__`, the public methods, then the ones with `_`. A setter follows its
  property at once. The attributes stand in the order given, created, state. A class that another one needs stands before
  it, not inside it.
- P-810 **(tool)** An attribute that only `__init__` sets and that others read is `self._title` with a property `title` and
  no setter. Before the lecture about properties it may be public.

## 9. Errors, files and output

- P-901 **(tool)** `except` names the error that is expected, never `Exception` and never nothing.
- P-902 **(tool)** No empty `except`: `pass` hides the error. An error that is left out with `continue` has a comment that
  says why.
- P-903 **(tool)** `raise` has a kind of error that fits and a text: `raise ValueError("the price is negative")`. A text
  with values in it is built first and then given: `warning_message = f"{price} is negative"`, then
  `raise ValueError(warning_message)` or `parser.error(warning_message)`. The ordinary output with `print` is free.
- P-904 **(tool)** Only `main` ends the program, with `sys.exit`. No `exit()`, no `quit()`.
- P-905 **(tool)** Text files are opened with `encoding="utf-8"`, because older versions of Python take what the system
  has.
- P-906 **(tool)** A file or a server is opened with `with`, which also closes it after an error. When writing fails,
  Python says so, and the program does not hide it.
- P-907 **(tool)** No `assert` in a program: Python can leave it out. An `if` with `raise` always works.
- P-908 **(tool)** Nothing that runs a text as a program: no `eval`, `exec`, `os.system`, `shell=True` or `pickle.load`.
- P-909 **(tool)** No `breakpoint()` in finished code.
- P-910 **(tool)** A `try` holds the one step that can fail, and a `break` or a `return` that follows it. A wrong value in
  the command is reported with `parser.error`. Our programs show every other message with `print`; a tool that other
  programs use writes it to `sys.stderr`.

## 10. Tests

- T-101 **(tool)** Tests use `unittest`. `test_name.py` tests `name.py` and lies beside it, or in the folder `tests/` with
  an empty `__init__.py`. The command is `python -m unittest`, so no file calls `unittest.main()`.
- T-102 **(tool)** Tests stand in a class `TestName(unittest.TestCase)`.
- T-103 **(tool)** The name of a test is a sentence that says what is true: `test_full_tank_takes_no_water`. It has at least
  three words behind `test_`. Wrong: `test_1`, `test_fill`, `test_level_must_be_positive`. Another method that nobody
  calls is a test with a wrong name, and `unittest` skips it without a word.
- T-104 **(tool)** `self.assertEqual(add(number=2, other_number=3), 5)` shows both values when it fails. For yes or no write
  `self.assertTrue(expr=is_open(hour=9), msg="closed at nine")`. No `assert`: it shows nothing. The whole value is
  compared, not a piece such as `message[:8]`.
- T-105 **(tool)** Every test checks something.
- T-106 **(tool)** A test never waits, neither for time nor for input.
- T-107 **(tool)** A test gives the same result in every run: no date of today, `random.seed(SEED)` before a function
  that uses chance, and files only in a `tempfile.TemporaryDirectory`, so not the ones that lie beside the program, and
  none that the test writes there: not `pathlib.Path("level.txt").write_text(...)`.
- T-108 Every change comes with a test that fails without it.
- T-109 **(tool)** The blocks of a test have comments that say what is prepared, done and expected, the first block too. A
  test of more than five rows has such blocks. Wrong: `# arrange`, `# assert`.
- T-110 **(tool)** Every program has tests, also one that is small. What only prints gets a function that a test can
  call, and `main` never decides alone: it has no `else` and no `match`, a function gives the answer. Only a `main` with
  parameters may choose, because a test can call it. A program that is not tested in its first lectures stands in
  `style-exceptions.txt` for this time.
- T-111 **(tool)** When three tests begin with the same lines, `setUp` holds them. Before the lecture about `setUp` it is a
  constant or a function that builds the object.
- T-112 **(tool)** A loop over many inputs shows the one that fails: `with self.subTest(colour=colour):`.
- T-113 **(tool)** A calculated decimal number is compared with `self.assertAlmostEqual(get_speed(30), 20.0)`.
- T-114 **(tool)** The result stands left and the expected value right. Two objects have names such as `first_tank` and
  `second_tank`, not `tank1` and `tank2`.
- T-115 **(tool)** The length of a list is checked before a test uses one of its items:
  `self.assertEqual(len(moves), 1)`, then `moves[0]`.
- T-116 **(tool)** The class of the tests has a docstring with its subject: `Water tank test fixture.`
- T-117 **(tool)** A sentence that the program gives and a test compares is a constant of the program:
  `self.assertEqual(problem, settings.LETTERS_MESSAGE)`. When the program puts it together, the test has one constant
  for it: `LENGTH_REASON = "Use at least 10 characters."  # for a password that is too short`. A part of a sentence in
  `assertIn` is the sentence too.

## 11. Commits

- G-101 One commit for one file, the test follows as a commit of its own. After every commit all programs work.
- G-102 The first line is `name: What it does`, an order with at most 72 characters, for example
  `shelf: Keep the books sorted`. The name is the file without its ending.
- G-103 A commit has only this one line: no second paragraph, no signature, no word about tools.
