"""
Translate a typed word into Morse code.
"""

# the key is a letter, the value is its Morse code
CODES = {
    "a": ".-", "b": "-...", "c": "-.-.", "d": "-..", "e": ".", "f": "..-.",
    "g": "--.", "h": "....", "i": "..", "j": ".---", "k": "-.-", "l": ".-..",
    "m": "--", "n": "-.", "o": "---", "p": ".--.", "q": "--.-", "r": ".-.",
    "s": "...", "t": "-", "u": "..-", "v": "...-", "w": ".--", "x": "-..-",
    "y": "-.--", "z": "--..",
}


def get_code(text: str) -> str:
    """
    Get the Morse code of a text, with ? for a character that the table does not have.
    """
    # one code for each letter, the table has only small letters
    letter_codes: list[str] = []
    for letter in text.lower():
        letter_codes.append(CODES.get(letter, "?"))
    return " ".join(letter_codes)


def main() -> None:
    """
    Ask for a word and print it in capital letters with its Morse code.
    """
    word = input("Word: ")

    # first a new key adds a pair, then a key that is there gets a new value
    message = {"text": word}
    message["code"] = get_code(word)
    message["text"] = word.upper()
    print(f"{message['text']}: {message['code']}")


if __name__ == "__main__":
    main()
