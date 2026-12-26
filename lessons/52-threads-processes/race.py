"""Two threads change the same number. Run: uv run race.py"""

from concurrent.futures import ThreadPoolExecutor
from threading import Lock
from time import sleep

account = {"money": 100}
lock = Lock()


def add_ten(_):
    old = account["money"]  # read
    sleep(0.01)  # the other thread comes in between
    account["money"] = old + 10  # write


def add_ten_safely(_):
    with lock:  # only one thread at a time
        add_ten(_)


for function in [add_ten, add_ten_safely]:
    account["money"] = 100
    with ThreadPoolExecutor(max_workers=2) as pool:
        list(pool.map(function, range(2)))
    print(function.__name__, account["money"])
