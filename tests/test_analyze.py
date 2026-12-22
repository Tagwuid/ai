from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_analyze_queues_job_and_returns_fake_result() -> None:
    job_id = "test-analyze-job"
    response = client.post(
        "/v1/analyze",
        json={
            "job_id": job_id,
            "recitation_id": "test-recitation",
            "surah": 1,
            "ayah": 1,
        },
    )

    assert response.status_code == 202
    assert response.json() == {"job_id": job_id, "status": "queued"}

    result = client.get(f"/v1/jobs/{job_id}")
    assert result.status_code == 200
    assert result.json() == {
        "job_id": job_id,
        "status": "completed",
        "word_errors": [],
        "rules": [
            {
                "rule_id": "madd",
                "word_index": 0,
                "verdict": "not_assessed",
                "confidence": 0.0,
            }
        ],
        "mode": "fake",
    }


def test_unknown_job_returns_404() -> None:
    assert client.get("/v1/jobs/unknown-test-job").status_code == 404


def test_invalid_surah_returns_422() -> None:
    response = client.post(
        "/v1/analyze",
        json={
            "job_id": "invalid-surah-job",
            "recitation_id": "test-recitation",
            "surah": 115,
            "ayah": 1,
        },
    )

    assert response.status_code == 422
