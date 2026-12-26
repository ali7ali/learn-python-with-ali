"""Lesson 09: answers to the tasks. Try first."""

# Task 1: how often can we double 1 before it is bigger than 1000?
number = 1
rounds = 0
while number <= 1000:
    number *= 2
    rounds += 1
print("Rounds:", rounds, "Number:", number)

# Task 2: the missing line was count -= 1
count = 3
while count > 0:
    print(count)
    count -= 1

# Task 3: print the text without the spaces
for letter in "deep learning":
    if letter == " ":
        continue
    print(letter, end="")
print()

# Optional 4: three tries for the password
tries = 0
while tries < 3:
    if input("Password: ") == "python":
        print("Welcome!")
        break
    tries += 1
if tries == 3:
    print("Too many tries")
