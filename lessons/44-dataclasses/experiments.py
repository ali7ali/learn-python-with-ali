"""Lesson 44: the settings of many experiments, in the style of a GPT config."""

import json
from dataclasses import asdict, dataclass, replace


@dataclass(frozen=True)
class GPTConfig:
    layers: int = 12
    heads: int = 12
    width: int = 768
    vocab_size: int = 50257
    dropout: float = 0.0

    @property
    def head_size(self) -> int:
        return self.width // self.heads


base = GPTConfig()
print(base.head_size)

for dropout in [0.0, 0.1, 0.2]:
    config = replace(base, layers=2, dropout=dropout)
    print(json.dumps(asdict(config)))

text = json.dumps(asdict(base))
print(GPTConfig(**json.loads(text)) == base)
