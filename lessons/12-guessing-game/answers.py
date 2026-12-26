"""Project 1: answers to the tasks. Try first.

This version lets the player choose the biggest number, and says how good it was.
"""

low = 1
high = int(input("Biggest number: "))
guesses = 1

print(f"Think of a number from {low} to {high}.")

while low <= high:
    middle = (low + high) // 2
    answer = input(f"Guess {guesses}: is it {middle}? (y / h / l) ").strip().lower()

    if answer == "y":
        break
    elif answer == "h":
        low = middle + 1
    elif answer == "l":
        high = middle - 1
    else:
        print("Please type y, h or l.")
        continue
    guesses += 1

if low > high:
    print("No number is left. One of the answers was wrong.")
elif guesses == 1:
    print("Lucky! Found it with one guess.")
else:
    print(f"Found it with {guesses} guesses.")
