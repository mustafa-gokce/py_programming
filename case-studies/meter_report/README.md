# Meter report

Reports the electricity used in each month, from the readings of a meter in `meter.csv`.
With `--html` it also writes the report as a page for the browser.

## Run

```
python report.py meter.csv --html report.html
python -m unittest
```

## Output

```
valid readings: 5
month    units
2027-01    145  ##############
2027-02    295  #############################
2027-03    150  ###############
total      590
line 6: invalid literal for int() with base 10: '17x5'
line 8: a row needs a day and a value
page written to report.html
```
