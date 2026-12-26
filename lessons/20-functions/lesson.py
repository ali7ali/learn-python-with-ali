"""Lesson 20: functions. Run: uv run lesson.py"""

from collections import Counter


# Step 1: define it once, call it often
def line():
    print("-" * 12)


line()
print("Training")
line()


# Step 2: give it a value
def greet(name):
    print(f"Hello, {name}!")


greet("Sara")
greet("Omar")


# Step 3: return gives a value back
def average(numbers):
    return sum(numbers) / len(numbers)


result = average([1.0, 0.5, 0.75])
print(result, result * 100)


def show_average(numbers):
    print(sum(numbers) / len(numbers))


nothing = show_average([1.0, 0.5, 0.75])
print(nothing)


# Step 4: return also ends the function
def grade(loss):
    if loss < 0.5:
        return "good"
    return "bad"


print(grade(0.2), grade(0.9))


# Step 5: a docstring explains the function
def share_correct(answers):
    """Return the share of answers that are True, from 0 to 1."""
    return sum(answers) / len(answers)


print(share_correct([True, True, False, True]))
help(share_correct)


# Step 6: split a problem into small functions
def clean(text):
    """Return the text in small letters, without full stops."""
    return text.lower().replace(".", "")


def top_words(text, count):
    """Return the most common words with their counts."""
    words = clean(text).split()
    return Counter(words).most_common(count)


print(top_words("The cat sat. The dog sat. The end.", 2))
