"""Lesson 09: ask again until the answer is a number. Run: uv run ask.py"""

while True:
    answer = input("How many images? ")
    if answer.isdigit():
        break
    print("Please type a whole number.")

print("Full batches:", int(answer) // 32)
