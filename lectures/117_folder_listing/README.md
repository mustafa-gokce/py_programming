# Listing a folder

Lists what is in the folder `holiday` and counts the file extensions.
For each file it also shows the month and the size.

## Run

```
python make.py
python peek.py holiday
python -m unittest
```

`make.py` gives the files fixed times and prints nothing.

## Output

```
file    beach.jpg    2026-07   27 bytes
file    harbour.jpg  2026-07   21 bytes
folder  maps
file    market.jpg   2026-08   20 bytes
file    notes.txt    2026-06   47 bytes
file    plan.txt     2026-05   27 bytes

.jpg: 3
.txt: 2
```
