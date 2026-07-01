from fastapi import APIRouter

from app.evidence.service import EvidenceService

router = APIRouter(
    prefix="/evidence",
    tags=["Evidence"],
)


@router.post("/collect")
def collect():

    return EvidenceService.collect()