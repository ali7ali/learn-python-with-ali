"""Lesson 16: answers to the tasks. Try first."""

# Task 1: a small phone book
phones = {"Sara": "0501", "Omar": "0502"}
phones["Lina"] = "0503"
print(phones.get("Ali", "unknown"))

# Task 2: count the letters
counts = {}
for letter in "banana":
    counts[letter] = counts.get(letter, 0) + 1
print(counts)

# Task 3: which experiment has the smallest loss?
losses = {"sgd": 0.42, "adam": 0.31, "none": 0.55}
best = None
for name, loss in losses.items():
    if best is None or loss < losses[best]:
        best = name
print(best, losses[best])

# Optional 4: standard settings, and changes from the user
standard = {"epochs": 3, "lr": 0.001, "seed": 1}
user = {"epochs": 10}
print(standard | user)
