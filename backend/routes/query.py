from fastapi import APIRouter

from backend.models.schemas import (
    QueryRequest
)

from graph.workflow import graph

router = APIRouter(
    prefix="/query",
    tags=["Query"]
)


@router.post("/")
def query_documents(request: QueryRequest):

    result = graph.invoke({

        "query": request.query

    })

    return result