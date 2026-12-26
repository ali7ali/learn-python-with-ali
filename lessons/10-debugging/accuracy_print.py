"""Lesson 10: the same bug, made visible. Run: uv run accuracy_print.py"""

answers = "10110"
guesses = "10010"

correct = 0
for answer, guess in zip(answers, guesses):
    if answer == guess:
        correct = 1
    print(f"{answer=} {guess=} {correct=}")

print("Accuracy:", correct / len(answers))
