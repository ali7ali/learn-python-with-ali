"""One careful function for all requests."""

import random
import time

import requests

TRY_AGAIN = {429, 500, 502, 503, 504}


def fetch(url: str, tries: int = 4, **options) -> dict:
    """Ask, and ask again if the server has a problem for a short time."""
    for number in range(tries):
        response = requests.get(url, timeout=10, **options)
        if response.status_code not in TRY_AGAIN or number == tries - 1:
            break
        wait = float(response.headers.get("Retry-After", 0.1 * 2**number))
        print(f"{response.status_code}, wait {wait} s")
        time.sleep(wait + random.uniform(0, 0.05))
    response.raise_for_status()
    return response.json()
