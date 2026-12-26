"""Lesson 13: lists. Run: uv run lesson.py"""

# Step 1: many values, one name
losses = [0.90, 0.52, 0.31, 0.35]
print(len(losses))
print(losses[0], losses[-1])
print(min(losses))

# Step 2: a slice is a new list
print(losses[1:3])
print(losses[:2])

# Step 3: a list can change, a string can't
losses[0] = 0.95
print(losses)

# Step 4: a list can grow and shrink
history = []
for loss in [0.9, 0.5, 0.3]:
    history.append(loss)
print(history)
last = history.pop()
print(last, history)

# Step 5: sort changes the list, sorted makes a new one
scores = [70, 95, 80]
print(sorted(scores))
print(scores)
print(scores.sort())
print(scores)

# Step 6: a list of lists is a table
image = [
    [0, 9, 0],
    [9, 9, 9],
    [0, 9, 0],
]
print(image[1])
print(image[0][1])
for row in image:
    print(sum(row))
