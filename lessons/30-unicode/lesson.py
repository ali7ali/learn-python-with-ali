"""Lesson 30: Unicode and bytes. Run: uv run lesson.py"""

import unicodedata

# Step 1: every character has a number
print(ord("A"), ord("é"), ord("م"), ord("🤖"))
print(chr(65), chr(1605))

# Step 2: from characters to bytes
for text in ["A", "é", "م", "🤖"]:
    data = text.encode("utf-8")
    print(text, len(data), list(data))

word = "مرحبا"
print(len(word), len(word.encode("utf-8")))

# Step 3: and back again
data = b"caf\xc3\xa9"
print(data, len(data))
print(data.decode("utf-8"))

# Step 4: the wrong table
print("café".encode().decode("cp1252"))
broken = "cafÃ©"
print(broken.encode("cp1252").decode("utf-8"))
print(data[:4].decode("utf-8", errors="replace"))

# Step 5: the same letter, written in two ways
one = "é"
two = "e\u0301"
print(one == two, len(one), len(two))
print(unicodedata.normalize("NFC", two) == one)
print(len("👩‍💻"), len("👩‍💻".encode()))
