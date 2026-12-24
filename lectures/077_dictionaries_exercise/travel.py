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
    Translate a word, one without a translation stands in brackets.
    """
    return words.get(word, f"[{word}]")


def translate(sentence: str, words: dict[str, str]) -> str:
    """
    Translate a sentence, one word after the other.
    """
    # translate each word, split without a separator leaves no empty parts
    translated_words: list[str] = []
    for word in sentence.lower().split():
        translated_words.append(translate_word(word=word, words=words))

    # expose the sentence, with one space between two words
    return " ".join(translated_words)


def main() -> None:
    """
    Ask for a sentence in English and print it in French.
    """
    sentence = input("English: ")
    print(f"French: {translate(sentence=sentence, words=WORDS)}")


if __name__ == "__main__":
    main()
