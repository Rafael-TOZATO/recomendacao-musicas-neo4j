import os
import sys
from pathlib import Path
from unittest.mock import MagicMock, patch

sys.path.insert(0, str(Path(__file__).parents[1]))

from fastapi import HTTPException
from fastapi.testclient import TestClient
from api.index import app, load_rows, local_recommendations, neo4j_recommendations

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
    assert health.json()["neo4j_connected"] is False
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


def test_live_neo4j_results_are_used_when_configured():
    record = {"id": "m900", "title": "Graph Song", "artist": "Artist", "genre": "Indie",
              "year": 2024, "popularity": 80, "evidence": ["Listener B"], "score": 9.8}
    session = MagicMock()
    session.run.return_value = [MagicMock(**{"data.return_value": record})]
    driver = MagicMock()
    driver.session.return_value.__enter__.return_value = session
    driver.__enter__.return_value = driver
    with patch.dict(os.environ, {"NEO4J_URI": "neo4j+s://example", "NEO4J_PASSWORD": "test-secret"}), \
         patch("api.index._driver", return_value=driver):
        result = neo4j_recommendations("u001", 5)
    assert result == [record]
    session.run.assert_called_once()


def test_configured_but_unavailable_neo4j_does_not_silently_fall_back():
    with patch.dict(os.environ, {"NEO4J_URI": "neo4j+s://example", "NEO4J_PASSWORD": "test-secret"}), \
         patch("api.index._driver", side_effect=RuntimeError("offline")):
        try:
            neo4j_recommendations("u001", 5)
        except HTTPException as exc:
            assert exc.status_code == 503
        else:
            raise AssertionError("Expected a 503 when configured Neo4j is unavailable")
