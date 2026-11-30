from fastapi.testclient import TestClient

from backend.main import app, CORS_ORIGINS


def test_cors_is_allowlisted_without_credentials():
    middleware = next(item for item in app.user_middleware if item.cls.__name__ == "CORSMiddleware")
    assert middleware.kwargs["allow_origins"] == CORS_ORIGINS
    assert middleware.kwargs["allow_credentials"] is False
    assert "*" not in CORS_ORIGINS


def test_health_endpoint_remains_available():
    response = TestClient(app).get("/health")
    assert response.status_code == 200


def test_health_does_not_claim_fabricated_resonance_or_ai_capability():
    response = TestClient(app).get("/health")
    payload = response.json()
    assert payload["status"] == "healthy"
    assert payload["chat_enabled"] is False
    assert "resonance_level" not in payload


def test_root_identifies_this_as_a_prototype():
    payload = TestClient(app).get("/").json()
    assert payload["status"] == "prototype"
    assert payload["chat_enabled"] is False
