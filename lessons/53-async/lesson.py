"""Lesson 53: async and await. Run: uv run lesson.py"""

import asyncio
from time import perf_counter, sleep


# Step 1: a function that can wait
async def ask(question, seconds):
    await asyncio.sleep(seconds)  # wait, and let others work
    return f"answer to {question}"


async def main():
    print(await ask("A", 0.1))


asyncio.run(main())


# Step 2: many together
async def one_by_one():
    for name in "ABC":
        await ask(name, 0.3)


async def together():
    async with asyncio.TaskGroup() as group:
        tasks = [group.create_task(ask(name, 0.3)) for name in "ABC"]
    return [task.result() for task in tasks]


start = perf_counter()
asyncio.run(one_by_one())
print(f"one by one: {perf_counter() - start:.1f} s")

start = perf_counter()
answers = asyncio.run(together())
print(f"together:   {perf_counter() - start:.1f} s", answers)


# Step 3: do not block
def heavy():
    sleep(0.3)  # a normal function: it stops everybody


async def blocking():
    async with asyncio.TaskGroup() as group:
        for _ in range(3):
            group.create_task(bad())


async def bad():
    heavy()


async def in_threads():
    async with asyncio.TaskGroup() as group:
        for _ in range(3):
            group.create_task(asyncio.to_thread(heavy))


for function in [blocking, in_threads]:
    start = perf_counter()
    asyncio.run(function())
    print(f"{function.__name__}: {perf_counter() - start:.1f} s")


# Step 4: limits
async def polite():
    limit = asyncio.Semaphore(2)

    async def limited(name):
        async with limit:
            return await ask(name, 0.2)

    return await asyncio.gather(*[limited(name) for name in "ABCDEF"])


start = perf_counter()
print(len(asyncio.run(polite())), f"answers in {perf_counter() - start:.1f} s")


async def impatient():
    try:
        async with asyncio.timeout(0.1):
            await ask("Z", 5)
    except TimeoutError:
        print("too slow, we stop")


asyncio.run(impatient())


# Step 5: a queue with one worker
async def worker(queue):
    while True:
        job = await queue.get()
        await asyncio.sleep(0.1)
        print("done:", job)
        queue.task_done()


async def shop():
    queue = asyncio.Queue()
    task = asyncio.create_task(worker(queue))
    for job in ["tea", "coffee", "juice"]:
        await queue.put(job)
        print("order:", job)
    await queue.join()  # wait until all the jobs are done
    task.cancel()


asyncio.run(shop())
