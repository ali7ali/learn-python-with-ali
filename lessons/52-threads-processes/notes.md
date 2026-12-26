## 1. The question

Eight downloads take 4 seconds, one after the other. How can a program do several things at once?

## 2. The six steps

| Step | What we learn |
| --- | --- |
| 1. Two kinds | Is it waiting, or calculating? |
| 2. Threads | Good for waiting |
| 3. The GIL | Only one thread runs Python code at a time |
| 4. Processes | Good for calculating |
| 5. Race | Two threads change the same value |
| 6. No GIL | Free-threaded Python |

## 3. Which one do I take?

| Your program | Take |
| --- | --- |
| Waits for a few servers or files | `ThreadPoolExecutor` |
| Waits for very many | asyncio, lesson 53 |
| Calculates in Python | `ProcessPoolExecutor` |
| Calculates with NumPy or PyTorch | Often nothing: they already use several cores |

## 4. The pattern

```python
from concurrent.futures import ThreadPoolExecutor
from time import sleep


def download(name):
    sleep(0.5)
    return f"{name} is here"


if __name__ == "__main__":
    with ThreadPoolExecutor(max_workers=8) as pool:
        print(list(pool.map(download, ["a", "b", "c"])))
```

For calculations, write `ProcessPoolExecutor`. The rest stays the same. The results come back in the right order.

## 5. What we measured

Four heavy calculations, on a computer with four cores:

| | Normal Python 3.14 | Free-threaded 3.14t |
| --- | --- | --- |
| One by one | 3.6 s | 4.5 s |
| 4 threads | 4.1 s | 1.7 s |
| 4 processes | 1.7 s | 1.6 s |

Try it yourself: `uv run --python 3.14t calculating.py`

## 6. A safe value

```python
from threading import Lock

lock = Lock()
with lock:  # only one thread at a time
    ...
```

Even better: let each worker return its result, and share nothing.

## 7. In AI: the data loader

`loader.py` loads the next batches while the model works: from 4.0 to 0.9 seconds. In PyTorch, it's the option `num_workers` of the `DataLoader`. It uses processes.

## 8. Common mistakes

| Mistake | Fix |
| --- | --- |
| Threads for calculations in Python | Processes |
| No `if __name__ == "__main__":` | Put the start of the program under it |
| Many threads change one value | Return results, or use a lock |
| Very small jobs | Few, big parts |

## 9. Your turn

1. Ask three servers at the same time.
2. Calculate a big sum in four parts.
3. Write a counter that is safe.

## 10. Check yourself

1. You ask an AI model on the internet 20 questions. Threads or processes?
2. Why don't four threads calculate faster in the normal Python?
3. Why is `count += 1` in many threads dangerous?

## Answers

**Tasks:** see `answers.py`.

**Check yourself:** 1. Threads. Your program only waits. 2. The GIL: only one of them runs Python code at a time. 3. It reads, adds and writes. Another thread can come in between.

## Read more

- [concurrent.futures](https://docs.python.org/3/library/concurrent.futures.html)
- [Free-threaded Python](https://docs.python.org/3/howto/free-threading-python.html)
