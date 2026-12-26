"""Lesson 10: stop in the middle and look around. Run: uv run accuracy_stop.py"""

answers = "10110"
guesses = "10010"

correct = 0
for answer, guess in zip(answers, guesses):
    if answer == guess:
        correct = 1
    breakpoint()

print("Accuracy:", correct / len(answers))
