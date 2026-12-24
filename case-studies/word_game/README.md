# Word game

Guess a hidden word of five letters with six guesses.
`PLAN.txt` has the rules and the steps.
The words stand in `words.txt`, and the result of each game goes into `results.json`.

## Run

```
python game.py
python -m unittest
```

## Output

The third game, with the statistics of all three:

```
Your guess: lemon
Marks:      ??...
Your guess: plant
Marks:      +++.?
Your guess: plate
Marks:      +++++
Right! Guesses: 3
Games: 3, lost: 1
1 |
2 |
3 |##
4 |
5 |
6 |
```

The word is chosen by chance, so your game is a different one.
