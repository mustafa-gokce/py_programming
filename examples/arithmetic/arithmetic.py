import random

QUESTION_COUNT = 5

# the same seed gives the same questions in every run, for testing
random.seed(1)

# the count starts before the loop, like a total
right_count = 0

# one iteration for each question, with two new random numbers
for question_number in range(1, QUESTION_COUNT + 1):
    first_number = random.randint(12, 19)
    second_number = random.randint(3, 9)

    # ask again until the input is a whole number
    while True:
        answer = input(f"Question {question_number}: {first_number} x {second_number} = ")
        try:
            number = int(answer)
            break
        except ValueError:
            print("Please type a whole number.")

    # only a right answer is counted, a wrong one shows the result
    if number == first_number * second_number:
        print("Right.")
        right_count += 1
    else:
        print(f"Wrong, it is {first_number * second_number}.")

# not indented, so it runs once, after the loop
print(f"Right answers: {right_count} of {QUESTION_COUNT}")
