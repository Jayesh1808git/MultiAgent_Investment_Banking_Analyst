from fastapi import APIRouter, HTTPException
from typing import List

try:
    from memory.memory_store import MemoryStore
    memory_store = MemoryStore()
except Exception as e:
    print(f"Warning: Memory store initialization failed: {e}")
    memory_store = None

router = APIRouter(
    prefix="/memory",
    tags=["Memory"]
)

@router.get("/")
@router.get("")
def get_memory():
    try:
        if memory_store is None:
            return []
        return memory_store.metadata
    except Exception as e:
        print(f"Error retrieving memory: {e}")
        return []
