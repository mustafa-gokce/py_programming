# Data classes

Reads the concerts of a CSV file as objects and lists them by day or by price.

## Run

```
python concerts.py concerts.csv --below 20 --by-price
python -m unittest
```

Without the two options the program shows all concerts by day.

## Output

```
2027-05-29  12.00  in  28 days  Silver Maple
2027-06-19  15.00  in  49 days  Paper Kites
2027-06-05  16.00  in  35 days  Quiet Engine
2027-07-03  18.50  in  63 days  Northern Lights
2027-09-04  19.50  in 126 days  The Night Trains
```
