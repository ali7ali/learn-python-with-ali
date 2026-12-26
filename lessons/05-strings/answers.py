"""Lesson 05: answers to the tasks. Try first."""

# Task 1: the first and the last three letters
word = "transformer"
print(word[:3], word[-3:])

# Task 2: clean the user input
city = "  DUBAI  "
print(city.strip().lower())

# Task 3: a line for the training log
step = 1500
loss = 0.04567
print(f"step {step:,} | loss {loss:.4f}")

# Optional 4: the word is the same in both directions
word = "level"
print(word[::-1])

# Optional 5: capitalize makes the first letter big and the others small
typed = "  sARA "
print(f"Hello {typed.strip().capitalize()}")
