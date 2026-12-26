"""Lesson 18: comprehensions. Run: uv run lesson.py"""

# Step 1: a loop that builds a list, in one line
words = ["Cat", "DOG", "Bird"]
clean = [word.lower() for word in words]
print(clean)

# Step 2: keep only some of them
losses = [0.9, 0.4, 0.7, 0.2]
good = [loss for loss in losses if loss < 0.5]
print(good)

# Step 3: one value or another
labels = ["good" if loss < 0.5 else "bad" for loss in losses]
print(labels)

# Step 4: dictionaries and sets
lengths = {word: len(word) for word in clean}
print(lengths)
sizes = {len(word) for word in clean}
print(sizes)

# Step 5: tables
grid = [[0, 0, 0] for _ in range(2)]
grid[0][0] = 1
print(grid)
flat = [number for row in grid for number in row]
print(flat)

# Step 6: no list needed
print(sum(loss < 0.5 for loss in losses))
