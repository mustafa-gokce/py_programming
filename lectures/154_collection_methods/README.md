# List and dictionary methods

Keeps the files that wait for an upload, with `extend`, `update`, `pop` and `del`.

## Run

```
python uploads.py
python -m unittest
```

## Output

```
Waiting: ['photo.jpg', 'film.mp4', 'report.pdf', 'map.png']
Together: 863 MB
Report first: ['report.pdf', 'film.mp4', 'photo.jpg', 'map.png']
Uploaded: report.pdf, 3 MB, still waiting: 2
Uploaded: photo.jpg, 4 MB, still waiting: 1
Uploaded: map.png, 6 MB, still waiting: 0
```
