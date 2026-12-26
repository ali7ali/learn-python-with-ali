# Lesson 69: tasks

The answers are in `answers.py`.

| Task | Hint | You should see |
| --- | --- | --- |
| 1. A picture has the shape (28, 28, 3) and whole numbers from 0 to 255. Make it ready for a model: numbers from 0 to 1, colors first, and a batch with one example. | `torch.from_numpy(picture).float() / 255`, then `permute(2, 0, 1)`, then `[None]` | `torch.Size([1, 3, 28, 28]) torch.float32 True` |
| 2. Repair the program below. There are two errors, one after the other. | Print the dtype and the shape of both sides. | `torch.Size([4, 2])` |
| 3. Write a function `describe(t)` that shows shape, dtype, device and the size in bytes. | `t.numel() * t.element_size()` | `(32, 10, 64) torch.float32 cpu 81920 bytes` |

```python
x = torch.from_numpy(np.ones((4, 3)))
weights = torch.ones(2, 3)
print((x @ weights).shape)
```

## Harder, optional

4. Write the softmax of lesson 68 with PyTorch, without `torch.softmax`, for a batch. Compare the two with `torch.allclose`.
5. Do you have a graphics card? Multiply two matrices of size 4000 x 4000 on the CPU and on the card, and compare the times.
