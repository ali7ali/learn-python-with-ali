"""Lesson 15: answers to the tasks. Try first."""

# Task 1: unpack a date
date = (2027, 1, 15)
year, month, day = date
print(f"{day}.{month}.{year}")

# Task 2: the first token, and all the others
start, *tokens = ["<start>", "I", "like", "cats"]
print(start)
print(tokens)

# Task 3: minutes and seconds
minutes, seconds = divmod(500, 60)
print(minutes, seconds)

# Optional 4: Fibonacci numbers with a double assignment
a, b = 0, 1
numbers = []
while a < 50:
    numbers.append(a)
    a, b = b, a + b
print(numbers)
