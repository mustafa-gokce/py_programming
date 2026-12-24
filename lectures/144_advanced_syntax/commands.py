"""
Answer one command for a shopping list, with match and again with if and elif.
"""

HELP_ANSWER = "the commands are add, remove and help"  # for the command help
UNKNOWN_ANSWER = "unknown command"  # for every other line


def get_answer_with_match(words: list[str]) -> str:
    """
    Get the answer to a command, chosen with match.
    """
    # compare the words with one pattern after the other, only the first that fits runs
    match words:
        # a text in quotes must be this word, the name item gets any second word
        case ["add", item]:
            answer = f"add {item} to the list"
        case ["remove", item]:
            answer = f"remove {item} from the list"
        case ["help"]:
            answer = HELP_ANSWER
        case _:
            answer = UNKNOWN_ANSWER

    # expose the answer
    return answer


def get_answer_with_if(words: list[str]) -> str:
    """
    Get the same answer, chosen with if and elif.
    """
    # compare the first word, here the number of words must be right too
    if len(words) == 2 and words[0] == "add":
        item = words[1]
        answer = f"add {item} to the list"
    elif len(words) == 2 and words[0] == "remove":
        item = words[1]
        answer = f"remove {item} from the list"
    elif words == ["help"]:
        answer = HELP_ANSWER
    else:
        answer = UNKNOWN_ANSWER

    # expose the answer
    return answer


def main() -> None:
    """
    Read a command, split it into words and print the answer of both forms.
    """
    words = input("command: ").split()

    # notify the user, both forms must give the same answer
    print(f"match: {get_answer_with_match(words)}")
    print(f"if: {get_answer_with_if(words)}")


if __name__ == "__main__":
    main()
