# tinygpt

A very small GPT that invents names of cities, one letter after the other.

```console
uv run --group ai train.py       # about 20 seconds on a laptop
uv run --group ai sample.py
```

Change a setting: `uv run --group ai train.py --n_layer 1`
