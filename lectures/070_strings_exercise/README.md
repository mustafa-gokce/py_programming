# Password checker

Asks for a new password until it keeps all the rules. The rules stand in `rules.py`.

## Run

```
python check.py
python -m unittest
```

## Output

With the passwords `summer` and `Summer-2026`:

```
Password: summer
Use at least 10 characters.
Add a digit.
Add a capital letter.
Password: Summer-2026
Good.
```
