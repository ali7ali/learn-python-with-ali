"""Lesson 46: count the steps, and see how they grow. Run: uv run lesson.py"""


# Step 1: count the steps of a simple search
def search_steps(numbers, wanted):
    steps = 0
    for number in numbers:
        steps += 1
        if number == wanted:
            break
    return steps


for n in [1000, 2000, 4000]:
    print(n, search_steps(range(n), wanted=-1))


# Step 3: every number with every number
def pair_steps(n):
    steps = 0
    for _ in range(n):
        for _ in range(n):
            steps += 1
    return steps


for n in [1000, 2000, 4000]:
    print(n, pair_steps(n))


# Step 4: cut it in half, again and again
def halving_steps(n):
    steps = 0
    while n > 1:
        n = n / 2
        steps += 1
    return steps


for n in [1000, 1_000_000, 1_000_000_000]:
    print(n, halving_steps(n))


# Step 6: how long is that, with 10 million steps in a second?
def pretty(steps):
    seconds = steps / 10_000_000
    if seconds < 1:
        return "less than a second"
    if seconds < 3600:
        return f"{seconds:.0f} seconds"
    return f"{seconds / 3600:.0f} hours"


n = 1_000_000
for name, steps in [("O(log n)", halving_steps(n)), ("O(n)", n), ("O(n²)", n * n)]:
    print(f"{name:<8} {steps:>17,} steps: {pretty(steps)}")
