from fastapi import APIRouter, HTTPException
import traceback

from groq import RateLimitError

from backend.models.schemas import (
    QueryRequest
)
from graph.workflow import graph

router = APIRouter(
    prefix="/query",
    tags=["Query"]
)


@router.post("")
def query_documents(request: QueryRequest):

    try:
        if not request.query or not request.query.strip():
            raise HTTPException(
                status_code=400,
                detail="Query cannot be empty"
            )

        result = graph.invoke({
            "query": request.query
        })
        return result
    except HTTPException:
        raise
    except RateLimitError as e:
        print(f"LLM rate limit error: {repr(e)}")
        traceback.print_exc()
        raise HTTPException(
            status_code=429,
            detail=(
                "External LLM rate limit exceeded. Please wait a few seconds and retry. "
                "If this continues, consider upgrading your model plan or reducing query length."
            )
        )
    except Exception as e:
        print(f"Query error: {repr(e)}")
        traceback.print_exc()
        raise HTTPException(
            status_code=500,
            detail=f"Query processing failed: {str(e)}"
        )
