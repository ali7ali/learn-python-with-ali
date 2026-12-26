"""Lesson 55: NumPy arrays. Run: uv run lesson.py"""

import numpy as np

# Step 1: an array
temps = np.array([21.5, 25.0, 30.5])
print(temps)
print(temps * 2)
print([21.5, 25.0, 30.5] * 2)

# Step 2: the shape
week = np.array([[21, 25, 30], [22, 26, 31]])
print(week.shape, week.ndim, week.size)

# Step 3: all the numbers have the same type
print(week.dtype, temps.dtype)
print(np.array([1, 2.5, 3]))
small = np.array([100, 120], dtype=np.int8)
print(small + small)

# Step 4: make an array without typing
print(np.zeros(3))
print(np.ones((2, 3)))
print(np.arange(0, 10, 2))
print(np.linspace(0, 1, 5))

# Step 5: calculate with all the numbers
print(temps * 1.8 + 32)
print(temps + np.array([1, 2, 3]))
print(np.round(np.sqrt(temps), 2))
print(temps > 24)
print(np.where(temps > 24, "warm", "cool"))
