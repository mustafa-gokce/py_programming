import random

QUESTION_COUNT = 5  # questions in one run
SEED = 1  # start of the random numbers
MINIMUM_FIRST_FACTOR = 12  # smallest number in front of the x
MAXIMUM_FIRST_FACTOR = 19  # largest number in front of the x
MINIMUM_SECOND_FACTOR = 3  # smallest number behind the x
MAXIMUM_SECOND_FACTOR = 9  # largest number behind the x

# set the seed, every run asks the same questions
random.seed(SEED)

# create the count before the loop, right answers add to it
right_count = 0

# iterate over the questions, each one has two new numbers
for question_number in range(1, QUESTION_COUNT + 1):
    first_number = random.randint(MINIMUM_FIRST_FACTOR, MAXIMUM_FIRST_FACTOR)
    second_number = random.randint(MINIMUM_SECOND_FACTOR, MAXIMUM_SECOND_FACTOR)

    # ask again until the input is a whole number
    while True:
        answer = input(f"Question {question_number}: {first_number} x {second_number} = ")
        try:
            number = int(answer)
            break
        except ValueError:
            print("Please type a whole number.")

    # check the answer, only a right one is counted
    if number == first_number * second_number:
        print("Right.")
        right_count += 1
    else:
        print(f"Wrong, it is {first_number * second_number}.")

# show the count, this line is not indented and runs once
print(f"Right answers: {right_count} of {QUESTION_COUNT}")
