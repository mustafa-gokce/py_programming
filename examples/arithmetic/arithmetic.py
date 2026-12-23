import random

QUESTION_COUNT = 5

# the same seed gives the same questions in every run, for testing
random.seed(1)


def ask_number(question: str) -> int:
    """
    Ask until the input is a whole number, and return the number.
    """
    while True:
        try:
            return int(input(question))
        except ValueError:
            print("Please type a whole number.")


def ask_question(question_number: int) -> bool:
    """
    Ask one multiplication, show the result and tell whether the answer is right.
    """
    first_number = random.randint(12, 19)
    second_number = random.randint(3, 9)
    number = ask_number(f"Question {question_number}: {first_number} x {second_number} = ")

    # only a wrong answer shows the result
    if number == first_number * second_number:
        print("Right.")
        return True
    print(f"Wrong, it is {first_number * second_number}.")
    return False


# the count starts before the loop, like a total
right_count = 0

# one iteration for each question, only a right answer is counted
for question_number in range(1, QUESTION_COUNT + 1):
    if ask_question(question_number):
        right_count += 1

# not indented, so it runs once, after the loop
print(f"Right answers: {right_count} of {QUESTION_COUNT}")
