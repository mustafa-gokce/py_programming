# File organiser

Sorts the files of a folder into folders by type and month.
`mess.py` creates a test folder `mess`, so that no real files are used.

## Run

```
python mess.py
python tidy.py mess
python -m unittest
```

With `--apply` at the end of the second command the program moves the files,
and with `--undo` it brings them back.

## Output

```
backup.zip   -> other/2026-05/backup.zip
beach.jpg    -> pictures/2026-03/beach.jpg
harbour.JPG  -> pictures/2026-04/harbour.JPG
invoice.pdf  -> documents/2026-03/invoice.pdf
notes.txt    -> documents/2026-05/notes.txt
song.mp3     -> music/2026-04/song.mp3
Nothing was moved. Add --apply to move the files.
```

On Windows the paths have `\` in the place of `/`.
