## 1. Three questions

Can you repeat your best result? Then you must know the **seed**, the **settings** and the **data**.

## 2. Fix the seed

```python
rng = np.random.default_rng(settings.seed)  # one generator for everything
random.seed(0)  # the module random has its own
torch.manual_seed(0)  # and PyTorch, too
```

## 3. All settings in one frozen dataclass

```python
@dataclass(frozen=True)
class Settings:
    neighbors: int = 5
    scale: bool = False
    test_part: float = 0.3
    seed: int | None = 0


replace(base, neighbors=1)  # a copy with one change
```

## 4. Save one line for each run

Settings, result, time, versions of Python and NumPy, and a hash of the data. We use JSON lines: one JSON object in each line, always added at the end (`"a"`).

## 5. Compare with several seeds

| scale | neighbors | mean | std | min | max |
| --- | --- | --- | --- | --- | --- |
| False | 1 | 0.829 | 0.050 | 0.765 | 0.892 |
| False | 5 | 0.774 | 0.020 | 0.745 | 0.794 |
| False | 25 | 0.745 | 0.036 | 0.706 | 0.804 |
| True | 1 | 0.978 | 0.016 | 0.951 | 0.990 |
| True | 5 | 0.988 | 0.004 | 0.980 | 0.990 |
| True | 25 | 0.982 | 0.004 | 0.980 | 0.990 |

Scaling helps a lot, for every seed. The number of neighbors changes little, about as much as the luck.

## 6. Repeat an old run

```python
old = json.loads(lines[17])
names = [field.name for field in fields(Settings)]
settings = Settings(**{name: old[name] for name in names})
run(settings)  # the same result: 0.9902
```

## 7. In AI

Look for three things in a paper: several seeds, mean and standard deviation, and all the settings.
