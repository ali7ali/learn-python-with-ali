import pytest
from fastapi.testclient import TestClient

from runlog import Tracker
from runlog.web import make_app


@pytest.fixture
def client(tmp_path):
    path = tmp_path / "runs.db"
    tracker = Tracker(path)
    with tracker.run("<b>small</b>", {"rate": 0.1}) as run:
        run.log(1, loss=0.9)
        run.log(2, loss=0.5)
    tracker.close()
    return TestClient(make_app(path))


def test_page(client):
    page = client.get("/").text
    assert "rate=0.1" in page
    assert "/chart/loss.png" in page


def test_names_are_text_not_html(client):
    page = client.get("/").text
    assert "<b>small</b>" not in page
    assert "&lt;b&gt;small&lt;/b&gt;" in page


def test_chart(client):
    response = client.get("/chart/loss.png")
    assert response.headers["content-type"] == "image/png"
    assert response.content.startswith(b"\x89PNG")
    assert client.get("/chart/speed.png").status_code == 404


def test_api(client):
    assert client.get("/api/runs").json()[0]["settings"] == {"rate": 0.1}
