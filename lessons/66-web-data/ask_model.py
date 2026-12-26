"""Ask a model behind an API. Ours is only a toy. Run: uv run ask_model.py"""

import os

import requests
from practice_server import start

server = start()

# Your key belongs into the environment, never into the code
key = os.environ.get("PRACTICE_KEY", "")
question = {
    "model": "toy",
    "messages": [{"role": "user", "content": "What is a tensor?"}],
}
response = requests.post(
    f"{server}/chat",
    headers={"Authorization": f"Bearer {key}"},
    json=question,
    timeout=60,
)
print(response.status_code)
print(response.json())
