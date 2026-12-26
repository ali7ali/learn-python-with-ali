"""Three experiments, one function. Run: uv run experiments.py"""


def train(epochs, *, lr=0.01, batch_size=32, name="test"):
    """Pretend to train. After the star, every argument needs its name."""
    print(f"{name}: {epochs} epochs, lr {lr}, batches of {batch_size}")


BASE = {"epochs": 5, "batch_size": 64}

for lr in [0.1, 0.01, 0.001]:
    config = {**BASE, "lr": lr, "name": f"lr-{lr}"}
    train(**config)
