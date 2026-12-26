"""Lesson 48: answers to the tasks. Try first."""

from functools import cache


# Task 1: words with the same letters
def group_by_letters(words):
    groups = {}
    for word in words:
        key = tuple(sorted(word))
        groups.setdefault(key, []).append(word)
    return list(groups.values())


print(group_by_letters(["cat", "dog", "act", "god", "bird"]))


# Task 2: ways to go up the stairs, with steps of 1 or 2
@cache
def ways(stairs):
    if stairs <= 1:
        return 1
    return ways(stairs - 1) + ways(stairs - 2)


print(ways(4), ways(50))


# Task 3: which coins are they?
def which_coins(coins, amount):
    best = [[]]
    for a in range(1, amount + 1):
        options = [best[a - coin] + [coin] for coin in coins if coin <= a]
        best.append(min(options, key=len))
    return best[amount]


print(which_coins([1, 3, 4], 6))
