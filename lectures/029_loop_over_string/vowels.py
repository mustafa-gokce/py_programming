# small and capital letters, because "A" and "a" are different characters
VOWELS = "aeiouAEIOU"

# ask for a word, input returns it as a string
word = input("Type a word: ")

# create the count before the loop, each vowel adds to it
vowel_count = 0

# iterate over the letters of the word, from left to right
for letter in word:
    if letter in VOWELS:
        vowel_count += 1

# show the count, this line is not indented and runs once
print(f"Vowels in {word}: {vowel_count}")
