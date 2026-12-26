"""Lesson 07: answers to the tasks. Try first."""

# Task 1: even or odd
number = 7
if number % 2 == 0:
    print("even")
else:
    print("odd")

# Task 2: the strictest condition first
accuracy = 0.95
if accuracy >= 0.9:
    print("excellent")
elif accuracy >= 0.5:
    print("ok")
else:
    print("weak")

# Task 3: both conditions must be true
batch_size = 32
if batch_size > 0 and batch_size % 8 == 0:
    print("good batch size")
