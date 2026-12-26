"""Lesson 05: text and f-strings. Run: uv run lesson.py"""

# Step 1: a string is a row of characters
word = "tokenizer"
print(len(word))

# Step 2: one character
print(word[0], word[1], word[-1])

# Step 3: a part of the string
print(word[0:5])
print(word[:5], word[5:], word[-4:])

# Step 4: methods clean a string
answer = "  Great! "
clean = answer.strip().lower().replace("!", "")
print(clean == "great")
print(answer)

# Step 5: values inside a string
name = "Sara"
epoch = 3
print(f"Hello {name}, epoch {epoch} of {epoch + 7}")

# Step 6: choose the format
loss = 0.123456
accuracy = 0.9173
parameters = 7_000_000_000
print(f"loss: {loss:.3f}")
print(f"accuracy: {accuracy:.1%}")
print(f"parameters: {parameters:,}")
print(f"{loss=}")

# In AI: a prompt template
text = "I love this phone"
prompt = f"""Is this review positive or negative?
Review: {text}
Answer:"""
print(prompt)
