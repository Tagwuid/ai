from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.state import state


@pytest.fixture()
def client(monkeypatch: pytest.MonkeyPatch) -> Iterator[TestClient]:
    monkeypatch.delenv("TAGWUID_AI_MODE", raising=False)
    monkeypatch.delenv("HF_TOKEN", raising=False)
    with TestClient(app) as test_client:
        yield test_client


def test_live_returns_ok(client: TestClient) -> None:
    response = client.get("/health/live")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_ready_reports_fake_modules(client: TestClient) -> None:
    response = client.get("/health/ready")

    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "model_loaded": False,
        "modules": {"module1": "fake", "module2": "fake"},
    }


def test_health_alias_matches_ready(client: TestClient) -> None:
    assert client.get("/health").json() == client.get("/health/ready").json()


def test_ready_returns_503_in_real_mode_without_model(client: TestClient) -> None:
    original_real_mode = state.real_mode
    original_model_loaded = state.model_loaded
    try:
        state.real_mode = True
        state.model_loaded = False

        response = client.get("/health/ready")

        assert response.status_code == 503
        assert response.json() == {"status": "error", "model_loaded": False}
    finally:
        state.real_mode = original_real_mode
        state.model_loaded = original_model_loaded
