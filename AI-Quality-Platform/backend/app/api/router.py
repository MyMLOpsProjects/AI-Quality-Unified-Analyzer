from fastapi import APIRouter
from app.api.v1.endpoints.devices import router as device_router
from app.devices.api import router as android_router
from app.logs.api import router as log_router
from app.ai.api import router as ai_router
from app.evidence.api import router as evidence_router
from app.timeline.api import router as timeline_router
from app.investigation.api import router as investigation_router
from app.workflow.api import router as workflow_router

router = APIRouter()


@router.get("/ping")
async def ping():
    return {
        "message": "AQUA API is alive"
    }

router.include_router(device_router)
router.include_router(android_router)
router.include_router(log_router)
router.include_router(ai_router)
router.include_router(evidence_router)
router.include_router(timeline_router)
router.include_router(investigation_router)
router.include_router(workflow_router)