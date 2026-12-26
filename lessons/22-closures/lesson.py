"""Lesson 22: scope and closures. Run: uv run lesson.py"""


# Step 1: names inside a function stay inside
def square(x):
    result = x * x
    return result


print(square(4))
# print(result)  # NameError: name 'result' is not defined

# Step 2: where Python looks for a name
rate = 0.1


def show_rate():
    print(rate)  # not inside, so Python looks in the file


show_rate()


# Step 3: = inside makes a new, local name
def change_rate():
    rate = 0.5
    print("inside:", rate)


change_rate()
print("outside:", rate)


# Step 4: values in, values out
def next_step(step):
    return step + 1


step = 0
step = next_step(step)
step = next_step(step)
print(step)


# Step 5: a function that remembers
def make_scaler(factor):
    def scale(x):
        return x * factor

    return scale


double = make_scaler(2)
triple = make_scaler(3)
print(double(10), triple(10))


# Step 6: a function that remembers, and changes what it remembers
def make_counter():
    count = 0

    def counter():
        nonlocal count
        count += 1
        return count

    return counter


tick = make_counter()
print(tick(), tick(), tick())
other = make_counter()
print(other())
