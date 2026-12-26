"""Lesson 10: this program has a silent bug. Run: uv run accuracy.py"""

answers = "10110"
guesses = "10010"

correct = 0
for answer, guess in zip(answers, guesses):
    if answer == guess:
        correct = 1

print("Accuracy:", correct / len(answers))
