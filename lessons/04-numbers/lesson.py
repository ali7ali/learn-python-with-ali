"""Lesson 04: numbers and precision. Run: uv run lesson.py"""

import math

# Step 1: the operators
print(7 + 2, 7 - 2, 7 * 2, 7**2)

# Step 2: three kinds of division
print(1000 / 32)
print(1000 // 32)
print(1000 % 32)

# Step 3: the order
print(2 + 3 * 4)
print((2 + 3) * 4)
print(-(3**2), (-3) ** 2)

# Step 4: floats are close, not exact
print(0.1 + 0.2)
print(0.5 + 0.25)

# Step 5: compare safely
print(0.1 + 0.2 == 0.3)
print(math.isclose(0.1 + 0.2, 0.3))

# Many small errors add up
total = 0.0
total += 0.1
total += 0.1
total += 0.1
print(total)

# Rounding a number that is exactly in the middle
print(round(2.5), round(3.5))

# Whole numbers are exact, at any size
print(2**100)
