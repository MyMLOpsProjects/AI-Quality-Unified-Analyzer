from fastapi import APIRouter

from app.api.v1.endpoints.devices import router as device_router

router = APIRouter()

router.include_router(device_router)


@router.get("/ping")
def ping():
    return {
        "message": "AQUA API Alive"
    }