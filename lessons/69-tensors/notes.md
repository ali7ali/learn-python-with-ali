## 1. A tensor is an array

| NumPy | PyTorch |
| --- | --- |
| `np.array([1.0, 2.0])` | `torch.tensor([1.0, 2.0])` |
| `axis=0` | `dim=0` |
| float64 | float32 |
| `x.astype(np.float32)` | `x.float()` |
| `x.transpose(0, 3, 1, 2)` | `x.permute(0, 3, 1, 2)` |
| `x.swapaxes(-1, -2)` | `x.transpose(-1, -2)` |
| CPU only | CPU, or a graphics card |

Install it with `uv add torch`. It is a large download. A graphics card is not needed for this lesson.

## 2. From NumPy, and back

```python
torch.from_numpy(a)  # shares the memory with a
torch.tensor(a)  # its own copy
t.cpu().numpy()  # back to NumPy
t.sum().item()  # one normal Python number
t[0].tolist()  # a normal list
```

## 3. Three errors, three questions

| Message | Question | Repair |
| --- | --- | --- |
| `expected m1 and m2 to have the same dtype, but got: double != float` | dtype? | `x.float()` |
| `mat1 and mat2 shapes cannot be multiplied (2x3 and 2x3)` | shape? | print the shapes, then `.T`, `reshape` or `permute` |
| `Expected all tensors to be on the same device ...` | device? | `x = x.to(device)` |

## 4. Choose the device once

```python
if torch.accelerator.is_available():
    device = torch.accelerator.current_accelerator()
else:
    device = torch.device("cpu")

t = t.to(device)
```

## 5. In AI

`same.py` calculates the attention of lesson 60 in three ways: NumPy, PyTorch step by step, and `F.scaled_dot_product_attention`. All three give the same numbers.
