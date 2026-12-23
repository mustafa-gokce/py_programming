# the capital letters too, because "A" and "a" are different characters
VOWELS = "aeiouAEIOU"

# input returns the typed word as a string
word = input("Type a word: ")

# the count starts before the loop, or every iteration would set it back to zero
vowel_count = 0

# letter refers to one character of the word in each iteration, from left to right
for letter in word:
    if letter in VOWELS:
        vowel_count += 1

# not indented, so it runs once, after the loop
print(f"Vowels in {word}: {vowel_count}")
