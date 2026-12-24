"""
Chat with the program in the terminal, each class of chat has its own answers.
"""

# what HelpChat says about each topic
HELP_TEXTS = {"save": "Press Ctrl+S.", "copy": "Press Ctrl+C.", "undo": "Press Ctrl+Z."}


class Chat:
    """
    A chat that answers each line until the line is bye.
    """

    def run(self) -> None:
        """
        Ask for lines and print the answer to each one.
        """
        # the loop is written once, self.answer belongs to the class of this object
        while True:
            text = input("You: ")
            if text == "bye":
                break
            print(self.answer(text))

    def answer(self, text: str) -> str:
        """
        Get the answer to a line, a derived class overrides this method.
        """
        return "I have no answer."


class EchoChat(Chat):
    """
    A chat that repeats each line.
    """

    def answer(self, text: str) -> str:
        """
        Get the same line back.
        """
        return f"Echo: {text}"


class HelpChat(Chat):
    """
    A chat that tells the keys for a few tasks in an editor.
    """

    def answer(self, text: str) -> str:
        """
        Get the help for a topic, or the list of the topics.
        """
        return HELP_TEXTS.get(text, "Topics: save, copy, undo")


def main() -> None:
    """
    Start a chat that repeats each line.
    """
    echo = EchoChat()
    echo.run()


if __name__ == "__main__":
    main()
