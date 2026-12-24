# Meter report

Reads the readings of an electricity meter from `meter.csv`.
Two rows of the file are wrong.

## Run

```
python report.py
python -m unittest
```

## Output

The rows as they stand in the file, only the tests use `readings.py`:

```
['day', 'kwh']
['2027-01-01', '1200']
['2027-01-31', '1345']
['2027-02-14', '1510']
['2027-02-28', '1640']
['2027-03-15', '17x5']
['2027-03-31', '1790']
['2027-04-30', '1', '935']
```
