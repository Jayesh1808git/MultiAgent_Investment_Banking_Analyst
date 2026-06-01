from fastapi import FastAPI
from backend.routes.upload import router as upload_router
from backend.routes.query import router as query_router

app = FastAPI(
    title="Financial RAG System",
    version="1.0.0"
)

app.include_router(upload_router)
app.include_router(query_router)


@app.get("/")
def root():
    return {"message": "Financial RAG API Running"}