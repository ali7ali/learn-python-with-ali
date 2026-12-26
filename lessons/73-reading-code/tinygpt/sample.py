"""Invent new names. Train first. Run: uv run --group ai sample.py"""

import argparse
from pathlib import Path

import torch
from config import Config
from data import END, decode, names, vocab_size
from model import GPT

MODEL = Path(__file__).parent.parent / "out" / "model.pt"


@torch.no_grad()
def invent(model: GPT, config: Config, temperature: float) -> str:
    numbers = [END]
    while len(numbers) < 15:
        scores = model(torch.tensor([numbers[-config.block_size :]]))
        chances = torch.softmax(scores[0, -1] / temperature, dim=0)
        number = torch.multinomial(chances, 1).item()
        if number == END:
            break
        numbers.append(number)
    return decode(numbers[1:])


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--temperature", type=float, default=1.0)
    parser.add_argument("--seed", type=int, default=1)
    options = parser.parse_args()
    saved = torch.load(MODEL)
    config = Config(**saved["config"])
    model = GPT(config, vocab_size)
    model.load_state_dict(saved["model"])
    torch.manual_seed(options.seed)
    for _ in range(8):
        name = invent(model, config, options.temperature)
        print(name, "(real)" if name in names else "")


if __name__ == "__main__":
    main()
