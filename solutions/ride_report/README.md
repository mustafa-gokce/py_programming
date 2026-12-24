# Bike ride report: solution

Reports the distance and the speed of the bike rides in each month.
The rules stand in `exercises/ride_report/TASK.txt`.

## Run

```
python report.py rides.csv
python -m unittest
```

## Output

```
valid rides: 6
month        km   km/h
2027-01    30.0   20.0
2027-02    22.0   17.6
2027-03    69.5   19.4
total     121.5
line 4: a row needs a date, kilometres and minutes
line 6: invalid literal for int() with base 10: '1h05'
line 9: the minutes must be more than zero
```
