import random

QUESTION_COUNT = 5  # questions in one run
SEED = 1  # start of the random numbers
MINIMUM_FIRST_FACTOR = 12  # smallest number in front of the x
MAXIMUM_FIRST_FACTOR = 19  # largest number in front of the x
MINIMUM_SECOND_FACTOR = 3  # smallest number behind the x
MAXIMUM_SECOND_FACTOR = 9  # largest number behind the x

# set the seed, every run asks the same questions
random.seed(SEED)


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
    Ask one multiplication and get whether the answer is right.
    """
    first_number = random.randint(MINIMUM_FIRST_FACTOR, MAXIMUM_FIRST_FACTOR)
    second_number = random.randint(MINIMUM_SECOND_FACTOR, MAXIMUM_SECOND_FACTOR)
    question = f"Question {question_number}: {first_number} x {second_number} = "

    # check the answer, a right one ends the function
    number = ask_number(question)
    if number == first_number * second_number:
        print("Right.")
        return True

    # notify the user, only a wrong answer comes this far
    print(f"Wrong, it is {first_number * second_number}.")

    # expose the wrong answer
    return False


# create the count before the loop, right answers add to it
right_count = 0

# iterate over the questions, only a right answer is counted
for question_number in range(1, QUESTION_COUNT + 1):
    if ask_question(question_number):
        right_count += 1

# show the count, this line is not indented and runs once
print(f"Right answers: {right_count} of {QUESTION_COUNT}")
