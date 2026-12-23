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

UNKNOWN_CODE = "?"  # for a character that the table does not have


def get_code(text: str) -> str:
    """
    Get the Morse code of a text, with ? for a character that the table does not have.
    """
    # look up each letter, the table has only small ones
    letter_codes: list[str] = []
    for letter in text.lower():
        letter_codes.append(CODES.get(letter, UNKNOWN_CODE))

    # expose the code, with one space between two letters
    return " ".join(letter_codes)


def main() -> None:
    """
    Ask for a word and print it in capital letters with its Morse code.
    """
    word = input("Word: ")

    # create the message, a new key adds a pair and a known key gets a new value
    message = {"text": word}
    message["code"] = get_code(word)
    message["text"] = word.upper()

    # notify the user
    print(f"{message['text']}: {message['code']}")


if __name__ == "__main__":
    main()
