"""Lesson 08: for loops and range. Run: uv run lesson.py"""

# Step 1: one round for each character
for letter in "cat":
    print(letter)

# Step 2: range counts for us, and starts at 0
for i in range(3):
    print("Round", i)

# Step 3: start, stop and step
for i in range(2, 10, 3):
    print(i)

# Step 4: collect a result
total = 0
for number in range(1, 101):
    total += number
print("Sum:", total)

# Step 5: the position and the value
for position, letter in enumerate("cat"):
    print(position, letter)

# Step 6: two strings side by side
answers = "10110"
guesses = "10010"
correct = 0
for answer, guess in zip(answers, guesses):
    if answer == guess:
        correct += 1
print("Accuracy:", correct / len(answers))
