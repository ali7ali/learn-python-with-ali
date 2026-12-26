"""Lesson 18: answers to the tasks. Try first."""

# Task 1: the squares of 1 to 5
print([number**2 for number in range(1, 6)])

# Task 2: only the Python files
files = ["train.py", "data.csv", "model.py", "notes.md"]
print([file for file in files if file.endswith(".py")])

# Task 3: turn a dictionary around
vocab = {"the": 0, "cat": 1, "sat": 2}
print({number: word for word, number in vocab.items()})

# Optional 4: normalize, so that all numbers add up to 1
counts = [2, 3, 5]
total = sum(counts)
print([count / total for count in counts])
