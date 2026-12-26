"""All the settings in one place."""

import argparse
from dataclasses import dataclass, fields


@dataclass
class Config:
    # model
    block_size: int = 16  # how many letters the model can look back
    n_layer: int = 2
    n_head: int = 4
    n_embd: int = 32
    # training
    batch_size: int = 32
    max_steps: int = 1000
    learning_rate: float = 3e-3
    seed: int = 1


def from_command_line() -> Config:
    """Every field can be changed: --n_layer 1"""
    parser = argparse.ArgumentParser()
    for field in fields(Config):
        parser.add_argument(f"--{field.name}", type=field.type, default=field.default)
    return Config(**vars(parser.parse_args()))
