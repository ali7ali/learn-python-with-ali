"""Lesson 11: three ways to find the square root of 2. Run: uv run lesson.py"""

x = 2
tolerance = 0.0001

# Way 1: guess and check, in tiny steps
guess = 0.0
steps = 0
while guess * guess < x:
    guess += tolerance
    steps += 1
print(f"Guess and check: {guess:.4f} after {steps:,} steps")

# Way 2: bisection, cut the range in half
low = 0.0
high = 2.0
steps = 0
while high - low > tolerance:
    middle = (low + high) / 2
    if middle * middle < x:
        low = middle
    else:
        high = middle
    steps += 1
print(f"Bisection: {middle:.4f} after {steps} steps")

# Way 3: Newton, use the size of the mistake
guess = 1.0
steps = 0
while abs(guess * guess - x) > tolerance:
    guess = (guess + x / guess) / 2
    steps += 1
    print("  guess", steps, "is", guess)
print(f"Newton: {guess:.4f} after {steps} steps")
