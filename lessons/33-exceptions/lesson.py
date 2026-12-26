"""Lesson 33: exceptions. Run: uv run lesson.py"""


# Step 1 and 2: catch the error that you expect
def to_number(text):
    try:
        return float(text)
    except ValueError:
        return None


print(to_number("0.5"), to_number("n/a"))


# Step 3: two errors, two answers
def read_loss(record):
    try:
        return float(record["loss"])
    except KeyError:
        return "no loss"
    except ValueError as error:
        return f"bad loss: {error}"


print(read_loss({"loss": "0.5"}))
print(read_loss({"step": 1}))
print(read_loss({"loss": "n/a"}))


# Step 4: raise your own error, early and clear
def split_data(items, share):
    if not 0 < share < 1:
        raise ValueError(f"share must be between 0 and 1, not {share}")
    border = int(len(items) * share)
    return items[:border], items[border:]


print(split_data([1, 2, 3, 4, 5], 0.8))
try:
    split_data([1, 2, 3, 4, 5], 80)
except ValueError as error:
    print("ValueError:", error)


# Step 5: else and finally
def load(text):
    try:
        number = int(text)
    except ValueError:
        print("not a number")
    else:
        print("got", number)
    finally:
        print("done")


load("7")
load("seven")
