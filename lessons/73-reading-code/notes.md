## 1. The method

| Step | Question |
| --- | --- |
| 1. Run it | What goes in, and what comes out? |
| 2. Entry | Where does it start? Search for `__main__`, or `[project.scripts]` |
| 3. Config | What are B, T and C? |
| 4. Model | Last class first, and `forward` before `__init__` |
| 5. Shapes | Write the shape next to every line, then check it |
| 6. Change | Change one thing. First guess, then run |

## 2. Our example: tinygpt

```console
$ cd tinygpt
$ uv run --group ai train.py
$ uv run --group ai sample.py --temperature 0.5
```

It learns 278 names of cities, and invents new ones, letter by letter.

## 3. Three letters

| Letter | Meaning | In tinygpt |
| --- | --- | --- |
| B | batch, how many examples | 32 |
| T | time, how many positions | 16 |
| C | channels, numbers for each position | 32 |

## 4. Attention, with shapes

```python
B, T, C = x.shape  # (32, 16, 32)
q, k, v = self.qkv(x).split(C, dim=2)  # 3 x (32, 16, 32)
q = q.view(B, T, 4, 8).transpose(1, 2)  # (32, 4, 16, 8)
y = F.scaled_dot_product_attention(q, k, v, is_causal=True)
y = y.transpose(1, 2).reshape(B, T, C)  # (32, 16, 32)
```

`shapes.py` prints the real shape of every part.

## 5. Read real code

- `inspect.getsource(torch.nn.Linear.forward)` shows code from your own computer.
- In VS Code, F12 goes to the definition of a name.
- [nanoGPT](https://github.com/karpathy/nanoGPT) is old, but short and clear. [nanochat](https://github.com/karpathy/nanochat) is its successor.

## 6. Be careful

A file with weights can contain a program. Keep the normal `torch.load(path)`. Do not write `weights_only=False` for files from strangers. And keep PyTorch up to date: versions before 2.10 had a hole here.
