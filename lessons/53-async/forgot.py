"""Without await, nothing happens. Run: uv run forgot.py"""

import asyncio


async def ask():
    return "answer"


async def main():
    result = ask()  # await is missing
    print(type(result))


asyncio.run(main())
