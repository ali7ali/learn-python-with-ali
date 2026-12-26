"""Lesson 32: regular expressions. Run: uv run lesson.py"""

import re

log = "epoch 1 loss 0.92, epoch 2 loss 0.51, epoch 10 loss 0.08"

# Step 1: find
print(re.findall(r"epoch", log))
print(re.findall(r"\d", log)[:5])

# Step 2: how many
print(re.findall(r"\d+", log)[:4])
print(re.findall(r"\d+\.\d+", log))
print(re.findall(r"colou?r", "color or colour"))

# Step 3: sets of characters
print(re.findall(r"[A-Z][a-z]+", "Ali and Sara study Python"))
print(re.findall(r"[^\w\s]", "Hi, there! Ready?"))

# Step 4: groups
print(re.findall(r"epoch (\d+) loss (\d+\.\d+)", log))
match = re.search(r"epoch (?P<epoch>\d+) loss (?P<loss>\d+\.\d+)", log)
print(match["epoch"], match["loss"])
print(re.search(r"accuracy", log))

# Step 5: replace
text = "Too   many    spaces.  Write to sara@example.com!"
print(re.sub(r"\s+", " ", text))
print(re.sub(r"\S+@\S+\.\w+", "<EMAIL>", text))
print(re.sub(r"(\d+)-(\d+)-(\d+)", r"\3.\2.\1", "2027-06-30"))

# Step 6: greedy, and not greedy
page = "<b>one</b> and <b>two</b>"
print(re.findall(r"<b>.*</b>", page))
print(re.findall(r"<b>(.*?)</b>", page))
