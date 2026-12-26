"""Project 1: play against every number from 1 to 100. Run: uv run check.py"""

most = 0
for secret in range(1, 101):
    low = 1
    high = 100
    guesses = 1
    while low <= high:
        middle = (low + high) // 2
        if secret == middle:
            break
        elif secret > middle:
            low = middle + 1
        else:
            high = middle - 1
        guesses += 1
    if low > high:
        print("Not found:", secret)
    most = max(most, guesses)

print("Most guesses:", most)
