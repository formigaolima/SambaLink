from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_events_list_returns_demo_event():
    response = client.get("/events")
    assert response.status_code == 200
    assert response.json()[0]["id"] == "sample-brazilian-music-001"


def test_events_filter_by_city():
    response = client.get("/events", params={"city": "Milano"})
    assert response.status_code == 200
    assert all(item["city"] == "Milano" for item in response.json())


def test_unknown_event_returns_404():
    response = client.get("/events/not-real")
    assert response.status_code == 404


def test_event_submission_is_disabled():
    payload = {
        "title": "Community music night",
        "description": "A sample event description for testing only.",
        "city": "Milano",
        "country": "Italia",
        "starts_at": "2027-06-12T18:00:00Z",
    }
    response = client.post("/events", json=payload)
    assert response.status_code == 501
