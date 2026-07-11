from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.routes.upload import router as upload_router
from backend.routes.query import router as query_router
from backend.routes.memory import router as memory_router

app = FastAPI(
    title="Financial RAG System",
    version="1.0.0"
)

# CORS middleware to handle preflight requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(upload_router)
app.include_router(query_router)
app.include_router(memory_router)


@app.get("/")
def root():
    return {"message": "Financial RAG API Running"}