"""Train the model. Start here: uv run --group ai train.py"""

from dataclasses import asdict
from pathlib import Path

import torch
from config import from_command_line
from data import get_batch, vocab_size
from model import GPT
from torch.nn import functional as F

OUT = Path(__file__).parent.parent / "out"


def main() -> None:
    config = from_command_line()
    torch.manual_seed(config.seed)
    model = GPT(config, vocab_size)
    print(sum(p.numel() for p in model.parameters()), "numbers in the model")
    optimizer = torch.optim.AdamW(model.parameters(), lr=config.learning_rate)
    for step in range(config.max_steps + 1):
        x, y = get_batch(config.batch_size, config.block_size)
        scores = model(x)
        loss = F.cross_entropy(scores.flatten(0, 1), y.flatten())
        if step % 200 == 0:
            print(f"step {step:4}  loss {loss.item():.2f}")
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
    OUT.mkdir(exist_ok=True)
    torch.save({"config": asdict(config), "model": model.state_dict()}, OUT / "model.pt")


if __name__ == "__main__":
    main()
