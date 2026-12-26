"""Ask the service over the network. Start it first: uv run fastapi dev app.py"""

import requests

response = requests.post(
    "http://127.0.0.1:8000/guess",
    json={"length": 47.5, "depth": 15},
    timeout=10,
)
response.raise_for_status()
print(response.json())
