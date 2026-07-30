from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_feed_is_available() -> None:
    response = client.get("/api/feed")
    assert response.status_code == 200
    assert len(response.json()) >= 3


def test_campaigns_reference_signals() -> None:
    campaign = client.get("/api/campaigns").json()[0]
    assert campaign["signal_ids"]
    assert campaign["flow"]


def test_frontend_assets_are_available() -> None:
    assert client.get("/").status_code == 200
    assert client.get("/assets/styles.css").status_code == 200
