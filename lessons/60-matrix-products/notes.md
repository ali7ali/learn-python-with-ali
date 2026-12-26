## 1. The question

Two people buy fruit, and there are two shops with different prices. How much does each person pay in each shop? One small sign is enough: `@`.

## 2. The six steps

| Step | What we learn |
| --- | --- |
| 1. Row by column | Multiply, and add |
| 2. The rule | The two sizes in the middle must match |
| 3. `*` or `@` | Two different things |
| 4. Batches | Many tables at once |
| 5. einsum | A letter for each size |
| 6. einops | A name for each size |

## 3. Row by column

```python
import numpy as np

baskets = np.array([[2, 1, 0], [0, 3, 1]])  # 2 people, 3 kinds of fruit
prices = np.array([[3, 4], [5, 4], [10, 8]])  # 3 kinds of fruit, 2 shops
print(baskets @ prices)  # [[11 12] [25 20]]
```

The first number: 2 x 3 + 1 x 5 + 0 x 10 = 11.

**The rule:** `(2, 3) @ (3, 2)` gives `(2, 2)`. The two sizes in the middle must be equal, and they go away.

| Sign | What it does |
| --- | --- |
| `a * b` | Place by place, with broadcasting |
| `a @ b` | Row by column |

The order matters: `a @ b` is usually not `b @ a`.

## 4. Many tables at once

Only the last two sizes are multiplied. The ones before are the batch.

| Shapes | Result |
| --- | --- |
| `(32, 10, 64) @ (64, 16)` | `(32, 10, 16)` |
| `(32, 10, 64) @ (32, 64, 10)` | `(32, 10, 10)` |

Turn the last two sizes with `many.swapaxes(-1, -2)`. `many.T` turns **all** the sizes.

## 5. Letters and names

```python
np.einsum("pi,is->ps", baskets, prices)  # the same as baskets @ prices
np.einsum("pi->p", baskets)  # [3 4]: pieces of fruit for each person
```

A letter that is missing on the right is summed.

```python
from einops import rearrange

pictures = np.zeros((8, 28, 28, 3))
rearrange(pictures, "batch row column color -> batch color row column")  # (8, 3, 28, 28)
rearrange(pictures, "batch row column color -> batch (row column color)")  # (8, 2352)
```

## 6. In AI: attention

```python
def attention(queries, keys, values):
    size = keys.shape[-1]
    scores = queries @ keys.swapaxes(-1, -2) / np.sqrt(size)
    weights = softmax(scores)
    return weights @ values, weights
```

Two matrix products and one softmax. This is the heart of every transformer.

## 7. Common mistakes

| Mistake | Better |
| --- | --- |
| `weights * values` | `weights @ values` |
| `(2, 3) @ (2, 3)` | `(2, 3) @ (3, 2)` |
| `many.T` with a batch | `many.swapaxes(-1, -2)` |
| The wrong order | Write the shapes next to the code |

## 8. Your turn

1. Which products work? First on paper.
2. How alike are these words?
3. The same with einsum.

## 9. Check yourself

1. What is the shape of `(5, 7) @ (7, 2)`?
2. What does `np.einsum("ij->ji", a)` do?
3. Why does `np.einsum("pi->p", baskets)` add up the fruit?

## Answers

**Tasks:** see `answers.py`.

**Check yourself:** 1. `(5, 2)`. 2. It turns the table, like `a.T`. 3. The letter `i` is missing on the right.

## Read more

- [numpy.matmul](https://numpy.org/doc/stable/reference/generated/numpy.matmul.html)
- [numpy.einsum](https://numpy.org/doc/stable/reference/generated/numpy.einsum.html)
- [einops](https://einops.rocks/)
