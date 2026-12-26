"""Lesson 50: how Python runs your code. Run: uv run lesson.py"""

import gc
import sys


# Step 1: Python turns the text into small instructions
def add(a, b):
    return a + b


print(type(add.__code__.co_code), len(add.__code__.co_code) > 0)

# Step 3: a number is an object, and that needs space
print(sys.getsizeof(1), sys.getsizeof(3.14))


# Step 4: when is an object thrown away?
class Model:
    def __init__(self, name):
        self.name = name

    def __del__(self):
        print("free:", self.name)


a = Model("first")
b = a
print("two names")
del a
print("one name")
b = None
print("no name")

# Step 5: two objects that hold each other
gc.disable()  # only for this test: the cleaner should wait
x = Model("x")
y = Model("y")
x.friend = y
y.friend = x
x = y = None
print("still there")
gc.collect()
gc.enable()
print("done")
