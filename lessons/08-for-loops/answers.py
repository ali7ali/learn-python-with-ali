"""Lesson 08: answers to the tasks. Try first."""

# Task 1: count down
for i in range(5, 0, -1):
    print(i)
print("Start!")

# Task 2: how many times is the letter e in the text?
count = 0
for letter in "the model reads the text":
    if letter == "e":
        count += 1
print("Letter e:", count)

# Task 3: the positions of the wrong guesses
answers = "10110"
guesses = "10010"
for position, (answer, guess) in enumerate(zip(answers, guesses)):
    if answer != guess:
        print("Wrong at position", position)

# Optional 4: the sum of all even numbers up to 100
total = 0
for number in range(2, 101, 2):
    total += number
print("Even numbers:", total)
