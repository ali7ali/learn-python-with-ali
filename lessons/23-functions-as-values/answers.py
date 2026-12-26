"""Lesson 23: answers to the tasks. Try first."""

# Task 1: sort words by their length
words = ["attention", "is", "all", "you", "need"]
print(sorted(words, key=len))

# Task 2: the word with the highest chance
chances = {"mat": 0.61, "dog": 0.08, "moon": 0.31}
print(max(chances, key=chances.get))


# Task 3: run a list of cleaning functions, one after the other
def run_all(text, functions):
    """Send a text through every function in the list."""
    for function in functions:
        text = function(text)
    return text


print(run_all("  Hello World.  ", [str.strip, str.lower, lambda text: text.replace(".", "")]))
