"""
Word game: guess the hidden word.
"""

import marks
import results
import settings
import wordlist


def ask_guess(length: int) -> str:
    """
    Ask until the user types a valid guess.
    """
    while True:
        guess = input("Your guess: ").strip().lower()

        # problem must be empty
        problem = wordlist.get_problem(guess=guess, length=length)
        if not problem:
            return guess

        # warn the user, the loop asks again
        print(problem)


def play(secret: str) -> int:
    """
    Play one game and get the number of guesses, or 0 when the word is not found.
    """
    for number in range(1, settings.MAXIMUM_GUESS_COUNT + 1):
        guess = ask_guess(len(secret))
        print(f"Marks:      {marks.get_marks(secret=secret, guess=guess)}")

        # check the guess, the hidden word ends the game
        if guess == secret:
            print(f"Right! Guesses: {number}")
            return number

    # notify the user, no guess is left
    print(f"The word was {secret}.")

    # expose 0, the game is lost
    return 0


def main() -> None:
    """
    Play one game with a random hidden word, and save its result.
    Show the statistics of all games at the end.
    With a damaged results file no game starts, and the file stays as it is.
    """
    try:
        all_results = results.load_results(settings.RESULTS_FILE)
    except ValueError as error:
        # warn the user, the damaged file must not be overwritten
        print(error)
        return

    # play one game and save its result
    all_results.append(play(wordlist.choose_word()))
    results.save_results(path=settings.RESULTS_FILE, all_results=all_results)

    # show the statistics of all games
    print(results.get_summary(all_results))


if __name__ == "__main__":
    main()
