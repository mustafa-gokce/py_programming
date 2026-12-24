# Meter report

Reads the readings of a meter from `meter.csv` and names the rows that are wrong.

## Run

```
python report.py
python -m unittest
```

## Output

```
valid readings: 5
line 6: invalid literal for int() with base 10: '17x5'
line 8: a row needs a day and a value
```
