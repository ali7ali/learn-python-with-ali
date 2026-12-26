"""Lesson 53: answers to the tasks. Try first."""

import asyncio


# Task 1: tea and toast at the same time
async def make(what, seconds):
    await asyncio.sleep(seconds)
    print(what, "is ready")


async def breakfast():
    async with asyncio.TaskGroup() as group:
        group.create_task(make("tea", 0.2))
        group.create_task(make("toast", 0.1))


asyncio.run(breakfast())


# Task 2: try again, up to three times
tries = {"count": 0}


async def shaky_server():
    tries["count"] += 1
    await asyncio.sleep(0.01)
    if tries["count"] < 3:
        raise ConnectionError("no answer")
    return "here I am"


async def ask_again(function, times=3):
    for attempt in range(1, times + 1):
        try:
            return await function()
        except ConnectionError:
            if attempt == times:
                raise
            await asyncio.sleep(0.01 * attempt)


print(asyncio.run(ask_again(shaky_server)))


# Task 3: six jobs, two workers
async def worker(name, queue, done):
    while True:
        job = await queue.get()
        await asyncio.sleep(0.01)
        done.append((name, job))
        queue.task_done()


async def factory():
    queue = asyncio.Queue()
    done = []
    workers = [asyncio.create_task(worker(name, queue, done)) for name in "AB"]
    for job in range(6):
        await queue.put(job)
    await queue.join()
    for task in workers:
        task.cancel()
    return done


done = asyncio.run(factory())
print(sorted(job for _, job in done), {name for name, _ in done} == {"A", "B"})
