from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_live_websocket_events() -> None:
    with client.websocket_connect("/v1/live") as websocket:
        assert websocket.receive_json() == {
            "type": "ready",
            "module": "module1",
            "mode": "fake",
        }

        websocket.send_text("بِسْمِ")
        assert websocket.receive_json() == {
            "type": "word_reveal",
            "word_index": 0,
            "word": "بِسْمِ",
            "status": "correct",
        }
