"""
Translate an English sentence into French, word by word.
"""

# the key is an English word, the value is the French word
WORDS = {
    "good": "bon", "morning": "matin", "evening": "soir",
    "day": "jour", "my": "mon", "friend": "ami",
}


def translate_word(word: str, words: dict[str, str]) -> str:
    """
    Get the translation of a word, or the word in brackets when the dictionary does not have it.
    """
    return words.get(word, f"[{word}]")


def translate(text: str, words: dict[str, str]) -> str:
    """
    Get the translation of a sentence, one word after the other.
    """
    # split without a separator cuts at the spaces and leaves no empty parts
    translated: list[str] = []
    for word in text.lower().split():
        translated.append(translate_word(word=word, words=words))
    return " ".join(translated)


def main() -> None:
    """
    Ask for a sentence in English and print it in French.
    """
    sentence = input("English: ")
    print(f"French: {translate(text=sentence, words=WORDS)}")


if __name__ == "__main__":
    main()
