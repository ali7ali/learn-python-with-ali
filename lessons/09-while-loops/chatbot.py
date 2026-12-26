"""Lesson 09: a pretend chatbot with two ways to stop. Run: uv run chatbot.py"""

prepared = "I am a tiny chatbot.|This part is never shown."
max_tokens = 50

position = 0
reply = ""
while len(reply) < max_tokens:
    token = prepared[position]
    if token == "|":
        break
    reply += token
    position += 1

print(reply)
print("Tokens:", len(reply))
