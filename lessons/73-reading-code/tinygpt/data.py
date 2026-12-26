"""Turns names into numbers, and cuts batches."""

from pathlib import Path

import torch

END = 0  # the end of a name

names = (Path(__file__).parent / "cities.txt").read_text(encoding="utf-8").split()
letters = sorted(set("".join(names)))
vocab_size = len(letters) + 1
to_number = {letter: number for number, letter in enumerate(letters, start=1)}
to_letter = {number: letter for letter, number in to_number.items()}


def encode(name: str) -> list[int]:
    return [to_number[letter] for letter in name]


def decode(numbers: list[int]) -> str:
    return "".join(to_letter[number] for number in numbers)


stream = torch.tensor([number for name in names for number in [END, *encode(name)]] + [END])


def get_batch(batch_size: int, block_size: int) -> tuple[torch.Tensor, torch.Tensor]:
    starts = torch.randint(len(stream) - block_size, (batch_size,))
    x = torch.stack([stream[start : start + block_size] for start in starts])
    y = torch.stack([stream[start + 1 : start + block_size + 1] for start in starts])
    return x, y
