## 1. The project

You think of a number from 1 to 100. The computer finds it, and it never needs more than 7 guesses.

```
Think of a number from 1 to 100.
Is it 50? (yes / higher / lower) higher
Is it 75? (yes / higher / lower) lower
Is it 62? (yes / higher / lower) higher
Is it 68? (yes / higher / lower) yes
Found it! Guesses: 4
```

Try to write it on your own before you look at the code.

## 2. The plan

1. The number is between `low` and `high`.
2. Ask for the number in the middle.
3. Yes: finished.
4. Higher: move `low` up. Lower: move `high` down.
5. Go back to 2.

## 3. The program

```python
low = 1
high = 100
guesses = 1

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
```

## 4. Why every part is there

| Part | Why |
| --- | --- |
| `//` | We want a whole number |
| `strip` and `lower` | `" YES "` should work too |
| `+ 1` and `- 1` | The middle is already checked. Without them, the loop can get stuck. |
| `<=` | When one number is left, we still have to ask |
| `continue` | A word that we don't know is not a guess |
| The `if` after the loop | The loop can end without a yes, when an answer was wrong |

## 5. Why 7 guesses are enough

At most half of the numbers are left after each answer: 100, 50, 25, 12, 6, 3, 1. For 1000 numbers, 10 guesses are enough. For 1,000,000 numbers, 20 are enough.

## 6. Test it

| Test | Expected |
| --- | --- |
| Number 1 | Found with 6 guesses |
| Number 100 | Found with 7 guesses |
| The word `maybe` | It explains the words, and asks again |
| Always `higher` | It ends with a clear message |
| `check.py`, all numbers | `Most guesses: 7` |

Values at the border are called **edge cases**. Programs often break there.

## 7. Your turn

1. Let the player choose the biggest number.
2. Accept `y`, `h` and `l`.
3. Show the number of the guess in every question.

Harder: turn the game around. The computer takes a number, and you guess.

## Read more

- [bisect, the ready tool in Python for sorted data](https://docs.python.org/3/library/bisect.html)
- [random.randint](https://docs.python.org/3/library/random.html#random.randint)
- [Decision trees in scikit-learn](https://scikit-learn.org/stable/modules/tree.html)
