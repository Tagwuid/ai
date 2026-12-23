from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, Field

router = APIRouter()


class AnalyzeRequest(BaseModel):
    job_id: str
    recitation_id: str
    surah: int = Field(ge=1, le=114)
    ayah: int


jobs: dict[str, dict[str, object]] = {}


def _fake_result(job_id: str) -> dict[str, object]:
    return {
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


@router.post("/v1/analyze", status_code=status.HTTP_202_ACCEPTED)
async def analyze(request: AnalyzeRequest) -> dict[str, str]:
    jobs[request.job_id] = _fake_result(request.job_id)
    return {"job_id": request.job_id, "status": "queued"}


@router.get("/v1/jobs/{job_id}")
async def get_job(job_id: str) -> dict[str, object]:
    result = jobs.get(job_id)
    if result is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Job not found")
    return result
