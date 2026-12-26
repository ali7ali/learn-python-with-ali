"""Lesson 10: the bug is fixed. Run: uv run accuracy_fixed.py"""

answers = "10110"
guesses = "10010"

correct = 0
for answer, guess in zip(answers, guesses):
    if answer == guess:
        correct += 1

print("Accuracy:", correct / len(answers))
