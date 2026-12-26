"""Read code that is on your computer already. Run: uv run --group ai real.py"""

import inspect

import torch

source = inspect.getsource(torch.nn.Linear.forward)
print(source)
print(inspect.getsourcefile(torch.nn.Linear).split("site-packages")[-1])
