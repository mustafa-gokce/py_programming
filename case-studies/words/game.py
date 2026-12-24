"""
Word game: guess the hidden word.
"""

import marks
import results
import wordlist


def ask_guess(length: int) -> str:
    """
    Ask until the user types a valid guess.
    """
    while True:
        guess = input("Your guess: ").strip().lower()
        problem = wordlist.get_problem(guess=guess, length=length)
        if not problem:
            return guess
        print(problem)


def play(secret: str) -> int:
    """
    Play one game and get the number of guesses, or 0 when the word is not found.
    """
    for number in range(1, results.MAXIMUM_GUESSES + 1):
        guess = ask_guess(len(secret))
        print(f"Marks:      {marks.get_marks(secret=secret, guess=guess)}")
        if guess == secret:
            print(f"Right! Guesses: {number}")
            return number
    print(f"The word was {secret}.")
    return 0


def main() -> None:
    """
    Play one game with a random hidden word, save its result and show the statistics of all games.
    With a damaged results file no game starts, and the file stays as it is.
    """
    try:
        all_results = results.load_results(results.RESULTS_FILE)
    except ValueError as error:
        print(error)
        return
    all_results.append(play(wordlist.choose_word()))
    results.save_results(path=results.RESULTS_FILE, all_results=all_results)
    print(results.get_summary(all_results))


if __name__ == "__main__":
    main()
