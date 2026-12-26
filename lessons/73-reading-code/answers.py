"""Lesson 73: answers to the tasks. Try first."""

import sys
from pathlib import Path

import torch

sys.path.insert(0, str(Path(__file__).parent / "tinygpt"))
from config import Config
from data import decode, encode, vocab_size
from model import GPT

# Task 1: questions about data.py
print(vocab_size, encode("rome"), decode(encode("rome")))

# Task 2: how many numbers are in the model, for 1, 2 and 4 layers?
for n_layer in [1, 2, 4]:
    model = GPT(Config(n_layer=n_layer), vocab_size)
    print(n_layer, sum(p.numel() for p in model.parameters()))

# Task 3: too many letters. What breaks, and why?
model = GPT(Config(block_size=16), vocab_size)
try:
    model(torch.zeros(1, 17, dtype=torch.long))
except IndexError as error:
    print("IndexError:", error)
