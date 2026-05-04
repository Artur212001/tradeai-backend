from fastapi import APIRouter

router = APIRouter()

@router.get("/status")
def alerts_status():
    return {"status": "alerts ok"}