"""A real API: what does PyPI know about NumPy? Needs the internet. Run: uv run pypi.py"""

import requests

response = requests.get("https://pypi.org/pypi/numpy/json", timeout=10)
print(response.status_code, response.headers["Content-Type"])

data = response.json()
print(list(data))
print(data["info"]["version"])
print(data["info"]["summary"])
print(data["info"]["requires_python"])
