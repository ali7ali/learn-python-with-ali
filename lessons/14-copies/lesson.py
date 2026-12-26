"""Lesson 14: shared data and copies. Run: uv run lesson.py"""

import copy

# Step 1: two names, one list
weights = [0.5, 0.2]
best = weights
weights[0] = 9.9
print(best)

# Step 2: == compares the values, is asks: the same object?
a = [1, 2]
b = [1, 2]
c = a
print(a == b, a is b)
print(a == c, a is c)

# Step 3: a real copy
weights = [0.5, 0.2]
best = weights.copy()
weights[0] = 9.9
print(best)

# Step 4: a copy is only one level deep
layers = [[1, 2], [3, 4]]
saved = layers.copy()
layers[0][0] = 99
print(saved)

# Step 5: a deep copy copies everything inside, too
layers = [[1, 2], [3, 4]]
saved = copy.deepcopy(layers)
layers[0][0] = 99
print(saved)

# Step 6: numbers and strings never change, so sharing them is safe
x = 5
y = x
x = x + 1
print(x, y)
