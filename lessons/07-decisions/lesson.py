"""Lesson 07: decisions. Run: uv run lesson.py"""

# Step 1: a comparison is True or False
loss = 0.34
best_loss = 0.31
print(loss < best_loss)
print(0 < loss < 1)

# Step 2: if and else
if loss < best_loss:
    print("Better: save the model")
else:
    print("Not better")

# Step 3: elif, the first match wins
accuracy = 0.95
if accuracy >= 0.5:
    print("ok")
elif accuracy >= 0.9:
    print("excellent")
else:
    print("weak")

# Step 4: and, or, not
epochs_without_progress = 3
time_is_over = False
if epochs_without_progress >= 3 or time_is_over:
    print("Stop training")

# Step 5: values that count as false
name = ""
if not name:
    print("Please enter a name")
print(bool(0), bool(""), bool("0"))

# Step 6: match
command = "test"
match command:
    case "train":
        print("Training starts")
    case "test" | "check":
        print("Testing starts")
    case _:
        print("Unknown command")
