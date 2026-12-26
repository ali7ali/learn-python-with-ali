"""Lesson 11: answers to the tasks. Try first."""

# Task 1: the square root of 10. The range must contain the answer.
x = 10
low = 0.0
high = 10.0
while high - low > 0.0001:
    middle = (low + high) / 2
    if middle * middle < x:
        low = middle
    else:
        high = middle
print(f"Root of 10: {middle:.3f}")

# Task 2: how often can we cut 1,000,000 in half until 1 is left?
size = 1_000_000
rounds = 0
while size > 1:
    size = size / 2
    rounds += 1
print("Rounds:", rounds)

# Task 3: Newton for 2, with a bad first guess
guess = 100.0
steps = 0
while abs(guess * guess - 2) > 0.0001:
    guess = (guess + 2 / guess) / 2
    steps += 1
print(f"Newton: {guess:.4f} after {steps} steps")

# Optional 4: the cube root of 27
low = 0.0
high = 27.0
while high - low > 0.0001:
    middle = (low + high) / 2
    if middle**3 < 27:
        low = middle
    else:
        high = middle
print(f"Cube root of 27: {middle:.3f}")
