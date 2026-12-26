"""Lesson 15: tuples and unpacking. Run: uv run lesson.py"""

# Step 1: a small record that never changes
result = ("adam", 0.31, 12)
print(result[0], len(result))

# Step 2: unpack it into names
name, loss, epoch = result
print(name, loss, epoch)

# Step 3: swap two values
low = 9
high = 2
low, high = high, low
print(low, high)

# Step 4: the star takes the rest
first, *middle, last = [0.9, 0.6, 0.5, 0.3]
print(first, last)
print(middle)

# Step 5: a list of records
results = [(0.42, "sgd"), (0.31, "adam"), (0.55, "none")]
for loss, name in results:
    print(name, loss)
print(min(results))

# Step 6: two results at once
batches, left = divmod(1000, 32)
print(batches, left)
