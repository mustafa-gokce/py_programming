"""
Chat with the program in the terminal, each class of chat has its own answers.
"""

# what HelpChat says about each topic
HELP_TEXTS = {"save": "Press Ctrl+S.", "copy": "Press Ctrl+C.", "undo": "Press Ctrl+Z."}

TOPICS_ANSWER = f"Topics: {', '.join(HELP_TEXTS)}"  # for a line that is no topic
NO_ANSWER = "I have no answer."  # for a class without its own method answer
END_WORD = "bye"  # line that ends every chat


class Chat:
    """
    A chat that answers each line until the line is bye.
    """

    def run(self) -> None:
        """
        Ask for lines and print the answer to each one.
        """
        # iterate until the end word, this loop is written only once
        while True:
            text = input("You: ")
            if text == END_WORD:
                break

            # notify the user, self.answer belongs to the class of this object
            print(self.answer(text))

    def answer(self, text: str) -> str:
        """
        Answer a line, a derived class overrides this method.
        """
        return NO_ANSWER


class EchoChat(Chat):
    """
    A chat that repeats each line.
    """

    def answer(self, text: str) -> str:
        """
        Answer with the same line.
        """
        return f"Echo: {text}"


class HelpChat(Chat):
    """
    A chat that tells the keys for a few tasks in an editor.
    """

    def answer(self, text: str) -> str:
        """
        Answer with the help for a topic, or with the list of the topics.
        """
        return HELP_TEXTS.get(text, TOPICS_ANSWER)


def main() -> None:
    """
    Start a chat that repeats each line.
    """
    echo = EchoChat()
    echo.run()


if __name__ == "__main__":
    main()
