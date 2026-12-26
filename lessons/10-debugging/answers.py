"""Lesson 10: answers to the tasks. Try first."""

# Task 1: the trace of exercise.py. 3 never comes, because the stop is not included.
total = 0
for number in range(1, 3):
    total += number
    print(f"{number=} {total=}")

# Task 2: the fix
total = 0
for number in range(1, 4):
    total += number
print("1 + 2 + 3 =", total)

# Task 3: the smallest text that shows the bug is one big letter.
# The program counted "a", but not "A". The fix is lower().
count = 0
for letter in "A".lower():
    if letter == "a":
        count += 1
print("Letter a:", count)
