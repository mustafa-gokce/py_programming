# Web shopping list

A shopping list as a web page for one person on this computer. `PLAN.txt` has the steps.
Start `shopping.py` and open http://127.0.0.1:8000/ in the browser. Ctrl+C stops it.
The items stand in `shopping.json`.

## Run

```
python shopping.py
python -m unittest
```

## Output

The server prints one line for each request, here for an item that is added and removed:

```
Open http://127.0.0.1:8000/
GET / 200
GET /favicon.ico 404
POST /add 303
GET / 200
POST /remove 303
GET / 200
Stopped
```
