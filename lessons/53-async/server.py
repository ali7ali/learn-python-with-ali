"""A small inference server: many users, one model, and batches. Run: uv run server.py"""

import asyncio
from time import perf_counter

MAX_BATCH = 8


async def model(prompts):
    """sleep plays the GPU: one batch takes 0.2 seconds, small or full."""
    await asyncio.sleep(0.2)
    return [f"answer to {prompt}" for prompt in prompts]


async def worker(queue, sizes):
    while True:
        batch = [await queue.get()]  # wait for the first one
        while len(batch) < MAX_BATCH and not queue.empty():
            batch.append(queue.get_nowait())  # and take all that are waiting
        sizes.append(len(batch))
        answers = await model([prompt for prompt, _ in batch])
        for (_, future), answer in zip(batch, answers, strict=True):
            future.set_result(answer)


async def user(queue, name):
    future = asyncio.get_running_loop().create_future()  # an empty box for the answer
    await queue.put((name, future))
    return await future


async def serve(users):
    queue = asyncio.Queue()
    sizes = []
    task = asyncio.create_task(worker(queue, sizes))
    start = perf_counter()
    answers = await asyncio.gather(*[user(queue, f"user {i}") for i in range(users)])
    seconds = perf_counter() - start
    task.cancel()
    return answers, sizes, seconds


if __name__ == "__main__":
    answers, sizes, seconds = asyncio.run(serve(20))
    print(answers[0], "...", answers[-1])
    print("batches:", sizes)
    print(f"{len(answers)} answers in {seconds:.1f} s")
