import pytest
from fastapi.testclient import TestClient

from app.config import ConfigurationError, load_settings
from app.main import app


def test_real_mode_fails_startup_without_hf_token(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("TAGWUID_AI_MODE", "real")
    monkeypatch.delenv("HF_TOKEN", raising=False)

    with pytest.raises(ConfigurationError, match="HF_TOKEN is required"):
        with TestClient(app):
            pass


def test_fake_mode_does_not_require_secrets() -> None:
    assert load_settings({}) == load_settings({"TAGWUID_AI_MODE": "fake"})
