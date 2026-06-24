from fastapi import APIRouter, UploadFile, File
import shutil

from app.rag.ingest import parse_pdf
from app.rag.vectorstore import create_vectorstore

router = APIRouter()

@router.post("/upload")
async def upload_pdf(
    file: UploadFile = File(...)
):

    save_path = f"data/uploads/{file.filename}"

    with open(save_path, "wb") as buffer:
        shutil.copyfileobj(
            file.file,
            buffer
        )

    chunks = parse_pdf(save_path)

    create_vectorstore(chunks)

    return {
        "message": "PDF uploaded and indexed successfully"
    }