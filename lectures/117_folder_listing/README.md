# Listing a folder

Lists what is in the folder `holiday` and counts the file extensions.
For each file it also shows the parts of the path.

## Run

```
python peek.py holiday
python -m unittest
```

## Output

```
file    beach.jpg: stem beach, suffix .jpg, parent holiday
file    harbour.jpg: stem harbour, suffix .jpg, parent holiday
folder  maps
file    market.jpg: stem market, suffix .jpg, parent holiday
file    notes.txt: stem notes, suffix .txt, parent holiday
file    plan.txt: stem plan, suffix .txt, parent holiday

.jpg: 3
.txt: 2
```
