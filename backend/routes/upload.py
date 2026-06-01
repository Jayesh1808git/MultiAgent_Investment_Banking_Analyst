from fastapi import APIRouter, UploadFile, File, HTTPException
import shutil
import os

from backend.config import UPLOAD_DIR
from backend.services.pdf_services import PDFService
from backend.services.chunk_services import ChunkService
from backend.services.embedding_services import EmbeddingService
from backend.services.vector_services import VectorService

router = APIRouter(
    prefix="/upload",
    tags=["Upload"]
)

chunk_service = ChunkService()
embedding_service = EmbeddingService()
vector_service = VectorService()


@router.post("/")
async def upload_pdf(file: UploadFile = File(...)):

    try:

        if not file.filename.endswith(".pdf"):
            raise HTTPException(
                status_code=400,
                detail="Only PDF files allowed"
            )

        file_path = os.path.join(
            UPLOAD_DIR,
            file.filename
        )

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # Extract Text
        pages = PDFService.extract_content(file_path)

        # Chunking
        chunks = chunk_service.create_chunks(pages)

        # Embeddings
        texts = [chunk["text"] for chunk in chunks]

        embeddings = embedding_service.generate_embeddings(texts)

        # Store in FAISS
        vector_service.add_embeddings(
            embeddings,
            chunks
        )

        return {
            "message": "PDF processed successfully",
            "total_chunks": len(chunks)
        }
        

    except Exception as error:

        print("UPLOAD ERROR:")
        print(repr(error))

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )