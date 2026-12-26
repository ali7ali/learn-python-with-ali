"""Lesson 09: while, break and continue. Run: uv run lesson.py"""

# Step 1 and 2: repeat as long as the condition is true
loss = 1.0
steps = 0
while loss > 0.1:
    loss = loss / 2
    steps += 1
print("Steps:", steps, "Loss:", loss)

# Step 3: break leaves the loop at once
for token in "Hello!|secret":
    if token == "|":
        break
    print(token, end="")
print()

# Step 4: continue skips the rest of this round
for letter in "a-b-c":
    if letter == "-":
        continue
    print(letter)
