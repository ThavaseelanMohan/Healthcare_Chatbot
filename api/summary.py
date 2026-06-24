from fastapi import APIRouter
from app.services.summary_service import generate_summary

router = APIRouter()

@router.get("/summary")
async def summary():

    with open(
        "data/uploads/latest.txt",
        "r"
    ) as f:

        text = f.read()

    summary = generate_summary(text)

    return {
        "summary": summary
    }