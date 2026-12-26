"""Lesson 17: sets, Counter and defaultdict. Run: uv run lesson.py"""

from collections import Counter, defaultdict

# Step 1: every value only once
labels = ["cat", "dog", "cat", "cat", "dog"]
unique = set(labels)
print(len(labels), len(unique))
print(sorted(unique))

# Step 2: compare two groups
train = {"a.png", "b.png", "c.png"}
test = {"c.png", "d.png"}
print(train & test)
print(test - train)
print(len(train | test))

# Step 4: count things
counts = Counter(labels)
print(counts)
print(counts["cat"], counts["bird"])
print(counts.most_common(1))

# Step 5: group things
images = [("a.png", "cat"), ("b.png", "dog"), ("c.png", "cat")]
groups = defaultdict(list)
for file, label in images:
    groups[label].append(file)
print(groups["cat"])
print(dict(groups))
