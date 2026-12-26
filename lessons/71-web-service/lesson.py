"""Lesson 71: a small web service. Run: uv run lesson.py"""

from app import app
from fastapi.testclient import TestClient

client = TestClient(app)  # asks our app directly, without a network

# Step 1: a first address
response = client.get("/health")
print(response.status_code, response.json())

# Step 2: send data
response = client.post("/guess", json={"length": 38, "depth": 18})
print(response.status_code, response.json())

# Step 3: wrong data never reaches our function
for data in [{"length": 38}, {"length": "long", "depth": 18}, {"length": -5, "depth": 18}]:
    response = client.post("/guess", json=data)
    problem = response.json()["detail"][0]
    print(response.status_code, problem["loc"], problem["msg"])

# Step 4: the documentation is there already
paths = client.get("/openapi.json").json()["paths"]
print(list(paths))

# Step 5: other mistakes
print(client.get("/guess").status_code, client.get("/films").status_code)
