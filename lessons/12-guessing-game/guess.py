"""Project 1: think of a number, and the computer finds it. Run: uv run guess.py"""

low = 1
high = 100
guesses = 1

print(f"Think of a number from {low} to {high}.")

while low <= high:
    middle = (low + high) // 2
    answer = input(f"Is it {middle}? (yes / higher / lower) ").strip().lower()

    if answer == "yes":
        break
    elif answer == "higher":
        low = middle + 1
    elif answer == "lower":
        high = middle - 1
    else:
        print("Please type yes, higher or lower.")
        continue
    guesses += 1

if low <= high:
    print(f"Found it! Guesses: {guesses}")
else:
    print("No number is left. One of the answers was wrong.")
