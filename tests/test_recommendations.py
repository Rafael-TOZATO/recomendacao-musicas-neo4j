import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1]))

from fastapi.testclient import TestClient
from api.index import app, load_rows, local_recommendations

client = TestClient(app)


def test_demo_recommendations_are_ranked_and_exclude_heard_tracks():
    result = local_recommendations("u001", 8)
    heard = {row["musica_id"] for row in load_rows() if row["usuario_id"] == "u001"}
    assert result
    assert all(item["id"] not in heard for item in result)
    assert result == sorted(result, key=lambda x: (-x["score"], -x["popularity"], x["title"]))


def test_demo_recommendations_for_all_profiles():
    profiles = {row["usuario_id"] for row in load_rows()}
    assert len(profiles) == 5
    for profile in profiles:
        assert isinstance(local_recommendations(profile, 5), list)


def test_http_health_and_profiles():
    health = client.get("/api/health")
    profiles = client.get("/api/profiles")
    assert health.status_code == 200
    assert health.json()["mode"] == "demo"
    assert len(profiles.json()) == 5


def test_http_recommendations_and_unknown_profile():
    response = client.get("/api/recommendations", params={"user_id": "u001", "limit": 8})
    assert response.status_code == 200
    assert response.json()["count"] == 3
    assert response.json()["mode"] == "demo"
    assert client.get("/api/recommendations", params={"user_id": "missing"}).status_code == 404


def test_homepage_is_served():
    response = client.get("/")
    assert response.status_code == 200
    assert "SoundGraph" in response.text
