# Reminder

Tells you which chores are due again, and keeps them in `chores.json` in this folder.
It needs Python 3.12 or newer.

## Run

- Add a chore: `python remind.py --add "Clean the water filter" --days 30`
- See what is due: `python remind.py`
- Mark a chore as done: `python remind.py --done "Clean the water filter"`
- Run the tests: `python -m unittest`

## Output

After 30 days `python remind.py` prints the chore, before that `Nothing is due.`:

```
Clean the water filter
```
