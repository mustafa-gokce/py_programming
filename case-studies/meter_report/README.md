# Meter report

Reports the electricity used in each month, from the readings of a meter in `meter.csv`.
`example.html` is a small page with such a table, open it in the browser.

## Run

```
python report.py meter.csv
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
```
