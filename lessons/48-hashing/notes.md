## 1. The question

A dictionary finds one of a million keys in about one step. How? The key itself says where to look.

## 2. The six steps

| Step | What we learn |
| --- | --- |
| 1. Hash | A function turns a key into a number |
| 2. Boxes | The number says which box |
| 3. Collision | Two keys want the same box, so we compare the keys |
| 4. Keys | A key must not change |
| 5. Cache | `lru_cache` saves results |
| 6. Coins | Dynamic programming builds large answers from small ones |

## 3. A small dictionary

```python
def small_hash(key, size=8):
    return sum(ord(letter) for letter in key) % size
```

| Word | Sum | Box |
| --- | --- | --- |
| cat | 312 | 0 |
| dog | 314 | 2 |
| bird | 417 | 1 |
| act | 312 | 0, a collision with cat |

The whole class `SmallDict` is in `lesson.py`.

## 4. Which keys are allowed?

| Allowed | Not allowed |
| --- | --- |
| Strings, numbers, `None`, tuples of them | Lists, dictionaries, sets |

If a key could change, its hash would change too, and the dictionary would look in the wrong place.

## 5. A cache for a function

```python
from functools import lru_cache


@lru_cache(maxsize=1000)
def square(n):
    return n * n


square(4), square(4)
print(square.cache_info())  # CacheInfo(hits=1, misses=1, maxsize=1000, currsize=1)
```

LRU means "least recently used". When the cache is full, the result that was not used for the longest time goes away.

## 6. The fewest coins

```python
def fewest_coins(coins, amount):
    best = [0]
    for a in range(1, amount + 1):
        best.append(1 + min(best[a - coin] for coin in coins if coin <= a))
    return best


print(fewest_coins([1, 3, 4], 6))  # [0, 1, 2, 1, 1, 2, 2]
```

The function needs a coin with the value 1. Then every amount is possible.

## 7. In AI

- **Tokenizer:** a text repeats its words. `word_cache.py` splits 8,000 words, but it has to work for only 4 of them.
- **KV cache:** a model writes one token after the other. Without saved results, 1,000 new tokens mean 500,500 tokens to process. With them, 1,000.

A cache costs memory, and it saves time.

## 8. Common mistakes

| Mistake | Fix |
| --- | --- |
| A list as a key | A tuple |
| Saving `hash("cat")` in a file | Save the string, or use `hashlib` |
| A cache for the weather | Only for functions that always give the same result |
| A cache without a limit in a server | `lru_cache(maxsize=1000)` |

## 9. Your turn

1. Group words with the same letters.
2. Count the ways to climb stairs.
3. Say which coins are used.

## 10. Check yourself

1. Two different keys have the same hash. Is one of them lost?
2. Why can't a list be a key?
3. What do hits and misses mean?

## Answers

**Tasks:** see `answers.py`.

**Check yourself:** 1. No. The dictionary also saves and compares the keys. 2. It can change, and then its hash would be different. 3. A hit: the result was in the cache. A miss: it had to be calculated.

## Read more

- [functools.lru_cache](https://docs.python.org/3/library/functools.html#functools.lru_cache)
- [Why must dictionary keys be immutable?](https://docs.python.org/3/faq/design.html#why-must-dictionary-keys-be-immutable)
