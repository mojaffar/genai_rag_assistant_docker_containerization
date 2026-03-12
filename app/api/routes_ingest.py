from fastapi import APIRouter, UploadFile, File
import os
import shutil

from app.utils.document_loader import load_and_split_document
from app.vector_store.faiss_store import create_vector_store
from app.config import DATA_PATH

router = APIRouter(prefix="/ingest")


@router.post("/")
async def ingest(file: UploadFile = File(...)):

    file_location = os.path.join(DATA_PATH, file.filename)

    with open(file_location, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    docs = load_and_split_document(file_location)

    create_vector_store(docs)

    return {"message": "Document indexed successfully"}