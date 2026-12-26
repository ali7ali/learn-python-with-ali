## 1. The question

How can one program serve a thousand users? Like a good cook: the pots do the waiting.

## 2. The six steps

| Step | What we learn | Tool |
| --- | --- | --- |
| 1. await | Here I wait, and others can work | `async def`, `await`, `asyncio.run` |
| 2. Together | Many tasks at once | `asyncio.TaskGroup` |
| 3. Blocking | One slow function stops everybody | `asyncio.to_thread` |
| 4. Limits | Not too many, and not too long | `Semaphore`, `timeout` |
| 5. Queue | Orders and a worker | `asyncio.Queue` |
| 6. Server | Many users, one model | batches |

## 3. The pattern

```python
import asyncio


async def ask(question):
    await asyncio.sleep(0.3)  # plays a server
    return f"answer to {question}"


async def main():
    async with asyncio.TaskGroup() as group:
        tasks = [group.create_task(ask(name)) for name in "ABC"]
    print([task.result() for task in tasks])


asyncio.run(main())
```

Three questions take as long as one.

## 4. Threads, processes or async?

| | Threads | Processes | Async |
| --- | --- | --- | --- |
| Good for | Waiting, some jobs | Calculating | Waiting, very many jobs |
| Needs | Normal functions | Normal functions | `async` functions |
| Price | Some memory for each | Much memory for each | Everything that waits must be async |

## 5. Limits

```python
limit = asyncio.Semaphore(2)  # two at a time
async with limit:
    ...

async with asyncio.timeout(10):  # at most ten seconds
    ...
```

Use both inside an `async` function.

## 6. In AI: an inference server

`server.py` has a queue and one worker. The worker takes all the users that are waiting, at most 8, and gives them to the model as one batch. 20 users need 0.6 seconds, and not 4.

Real servers go one step further. After each token, finished users leave, and new ones come in. This is called continuous batching.

## 7. Common mistakes

| Mistake | Fix |
| --- | --- |
| `answer = ask("A")` | `answer = await ask("A")` |
| `time.sleep(1)` in an async function | `await asyncio.sleep(1)` |
| `await` in a loop, one after the other | A `TaskGroup` |
| Async for calculations | Processes |

## 8. Your turn

1. Tea and toast at the same time.
2. Ask a server again, at most three times.
3. Six jobs and two workers.

## 9. Check yourself

1. How many threads do 1,000 async tasks need?
2. What happens if one task calculates for 5 seconds without `await`?
3. Why does the server take several users at once?

## Answers

**Tasks:** see `answers.py`.

**Check yourself:** 1. One. 2. All the others wait. 3. A GPU can calculate many answers in one step, so one big order is better than many small ones.

## Read more

- [asyncio](https://docs.python.org/3/library/asyncio.html)
- [The asyncio HOWTO](https://docs.python.org/3/howto/asyncio.html)
