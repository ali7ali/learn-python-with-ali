"""A small server on your own computer, to practice. lesson.py starts it.

You don't have to understand this file. It plays an API with 25 books that sometimes fails.
"""

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
from urllib.parse import parse_qs, urlparse

BOOKS = [{"id": number, "title": f"Book {number}"} for number in range(1, 26)]
KEY = "my-secret-key"
calls = {"shaky": 0, "busy": 0}


class Practice(BaseHTTPRequestHandler):
    def answer(self, status: int, data: dict, headers: dict | None = None) -> None:
        body = json.dumps(data).encode()
        self.send_response(status)
        for name, value in {"Content-Type": "application/json", **(headers or {})}.items():
            self.send_header(name, value)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        url = urlparse(self.path)
        if url.path == "/books":
            page = int(parse_qs(url.query).get("page", ["1"])[0])
            part = BOOKS[(page - 1) * 10 : page * 10]
            more = page * 10 < len(BOOKS)
            self.answer(200, {"books": part, "next_page": page + 1 if more else None})
        elif url.path == "/shaky":  # works only every third time
            calls["shaky"] += 1
            if calls["shaky"] % 3:
                self.answer(503, {"error": "try again later"})
            else:
                self.answer(200, {"message": "finally"})
        elif url.path == "/busy":  # says how long you should wait
            calls["busy"] += 1
            if calls["busy"] % 2:
                self.answer(429, {"error": "too many requests"}, {"Retry-After": "1"})
            else:
                self.answer(200, {"message": "thank you for waiting"})
        else:
            self.answer(404, {"error": "not found"})

    def do_POST(self) -> None:
        question = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        if self.headers.get("Authorization") != f"Bearer {KEY}":
            self.answer(401, {"error": "wrong or missing key"})
        else:
            words = len(question["messages"][-1]["content"].split())
            text = f"You asked with {words} words."
            self.answer(200, {"answer": text, "usage": {"input_words": words}})

    def log_message(self, *args) -> None:
        """Print nothing for each request."""


def start() -> str:
    """Start the server in the background, and return its address."""
    server = ThreadingHTTPServer(("127.0.0.1", 0), Practice)
    Thread(target=server.serve_forever, daemon=True).start()
    return f"http://127.0.0.1:{server.server_port}"
