"""Lesson 23: functions as values. Run: uv run lesson.py"""

from functools import partial


# Step 1: a function is a value
def relu(x):
    return max(0, x)


def square(x):
    return x * x


f = relu
print(f(-5), f(5))
tools = {"relu": relu, "square": square}
print(tools["square"](5))


# Step 2: give a function to a function
def apply(function, numbers):
    return [function(number) for number in numbers]


print(apply(relu, [-2, 0, 3]))
print(apply(square, [-2, 0, 3]))

# Step 3: a small function without a name
print(apply(lambda x: x + 1, [-2, 0, 3]))

# Step 4: tell sorted, min and max what to look at
models = [("small", 0.42), ("large", 0.19), ("medium", 0.27)]
print(sorted(models, key=lambda model: model[1]))
print(min(models, key=lambda model: model[1]))
votes = {"cat": 3, "dog": 7, "bird": 2}
print(max(votes, key=votes.get))

# Step 5: map and filter
words = ["Cat", "DOG", "Bird"]
print(list(map(str.lower, words)))
print([word.lower() for word in words])
print(list(filter(str.isupper, words)))

# Step 6: fix some of the arguments
round2 = partial(round, ndigits=2)
print(round2(3.14159), round2(2.71828))
