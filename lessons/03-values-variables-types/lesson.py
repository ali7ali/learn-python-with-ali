"""Lesson 03: values, variables and types. Run: uv run python lesson.py"""

# Step 1: five kinds of values, and their types
print(type(32))
print(type(0.001))
print(type("cat"))
print(type(True))
print(type(None))

# Step 2: a name points to a value
batch_size = 32
print(batch_size)

# Step 3: two names, one value
a = 5
b = a
a = 7
print(a, b)

# The right side is calculated first, then the name moves
steps = 10
steps = steps + 1
print(steps)

# Step 4: the type decides what an operator does
print(2 + 2)
print("2" + "2")
print("32" * 2)

# Step 5: convert
print(int("32") * 2)
print(float("0.001"))
print(str(32) + " images")
print(int(3.9))  # cuts, does not round
print(bool("False"))  # any string that is not empty is True

try:
    int("3.9")
except ValueError as error:
    print("ValueError:", error)

# Step 6: the settings of a small AI model
model_name = "tiny-model"
learning_rate = 0.001
batch_size = 32
shuffle = True
checkpoint = None
print(model_name, learning_rate, batch_size, shuffle, checkpoint)
