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


def main() -> None:
    """
    Ask for a word and print it in capital letters with its Morse code.
    """
    word = input("Word: ")

    # look up each letter, the table has only small ones
    letter_codes: list[str] = []
    for letter in word.lower():
        letter_codes.append(CODES[letter])

    # create the message, a new key adds a pair and a known key gets a new value
    message = {"text": word}
    message["code"] = " ".join(letter_codes)
    message["text"] = word.upper()

    # notify the user
    print(f"{message['text']}: {message['code']}")


if __name__ == "__main__":
    main()
