# Photo renamer: solution

Gives the photos of a camera new names: a month, a label and a number.
The rules stand in `exercises/photo_renamer/TASK.txt`.

## Run

```
python mess.py
python rename.py mess lake
python -m unittest
```

With `--apply` at the end of the second command the program renames the photos.

## Output

```
IMG_2031.jpg -> 2027-05 lake 001.jpg
IMG_2032.jpg -> 2027-05 lake 002.jpg
IMG_2033.JPG -> 2027-05 lake 003.jpg
IMG_2040.jpg -> 2027-06 lake 004.jpg
Nothing was renamed. Add --apply to rename the photos.
```
