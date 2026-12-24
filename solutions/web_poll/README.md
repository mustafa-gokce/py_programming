# Web poll: solution

A web page on which people vote for a day, for one person on this computer.
The rules stand in `exercises/web_poll/TASK.txt`.
Start `poll.py` and open http://127.0.0.1:8000/ in the browser. Ctrl+C stops it.

## Run

```
python poll.py
python -m unittest
```

## Output

The server prints one line for each request, here for one vote:

```
Open http://127.0.0.1:8000/
GET / 200
GET /favicon.ico 404
POST /vote 303
GET / 200
Stopped
```
