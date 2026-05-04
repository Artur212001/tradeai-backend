from fastapi import APIRouter

router = APIRouter()

@router.get("/status")
def market_status():
    return {"status": "market ok"}