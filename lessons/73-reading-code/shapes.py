"""Which shape comes out of every part? Run: uv run --group ai shapes.py"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "tinygpt"))
from config import Config
from data import get_batch, vocab_size
from model import GPT

config = Config(n_layer=1)
model = GPT(config, vocab_size)


def show(name):
    def hook(module, inputs, output):
        print(f"{name:20} {tuple(output.shape)}")

    return hook


for name, module in model.named_modules():
    if name:
        module.register_forward_hook(show(name))

x, y = get_batch(config.batch_size, config.block_size)
print(f"{'input':20} {tuple(x.shape)}")
model(x)
