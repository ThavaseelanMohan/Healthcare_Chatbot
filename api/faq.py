from fastapi import APIRouter
from app.services.faq_service import generate_faqs

router = APIRouter()

@router.get("/faq")
async def faq():

    with open(
        "data/uploads/latest.txt",
        "r"
    ) as f:

        text = f.read()

    faqs = generate_faqs(text)

    return {
        "faqs": faqs
    }