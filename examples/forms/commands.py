"""
Answer one command for a shopping list, with match and again with if and elif.
"""


def main() -> None:
    """
    Read a command, split it into words and print the answer of both forms.
    """
    words = input("command: ").split()

    # match compares the words with one pattern after the other, only the first one that fits runs
    match words:
        # a text in quotes has to be this word, the name item gets whatever word stands there
        case ["add", item]:
            print(f"match: add {item} to the list")
        case ["remove", item]:
            print(f"match: remove {item} from the list")
        case ["help"]:
            print("match: the commands are add, remove and help")
        case _:
            print("match: unknown command")

    # with if and elif we check the number of words and take the second word ourselves
    if len(words) == 2 and words[0] == "add":
        item = words[1]
        print(f"if: add {item} to the list")
    elif len(words) == 2 and words[0] == "remove":
        item = words[1]
        print(f"if: remove {item} from the list")
    elif words == ["help"]:
        print("if: the commands are add, remove and help")
    else:
        print("if: unknown command")


if __name__ == "__main__":
    main()
