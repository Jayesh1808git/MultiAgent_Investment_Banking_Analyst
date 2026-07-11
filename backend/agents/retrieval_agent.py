from retrieval.hybrid_retriever import (
    HybridRetriever
)

from backend.services.embedding_services import (
    EmbeddingService
)

from memory.memory_store import (
    MemoryStore
)

retriever = HybridRetriever()

embedding_service = EmbeddingService()

memory_store = MemoryStore()


def retrieval_agent(state):

    query = state["query"]

    retrieval_type = state.get(
        "retrieval_type",
        "vector"
    )

    query_embedding = (
        embedding_service.generate_embeddings(
            [query]
        )
    )

    # ----------------------
    # VECTOR RETRIEVAL
    # ----------------------

    if retrieval_type == "vector":

        docs = retriever.search(
            query=query,
            query_embedding=query_embedding,
            top_k=3
        )

        return {

            "retrieved_docs": docs,

            "memory_context": []

        }

    # ----------------------
    # MEMORY RETRIEVAL
    # ----------------------

    elif retrieval_type == "memory":

        memories = memory_store.search(
            query=query,
            top_k=3
        )

        return {

            "retrieved_docs": [],

            "memory_context": memories

        }

    # ----------------------
    # HYBRID RETRIEVAL
    # ----------------------

    elif retrieval_type == "hybrid":

        docs = retriever.search(
            query=query,
            query_embedding=query_embedding,
            top_k=3
        )

        memories = memory_store.search(
            query=query,
            top_k=3
        )

        return {

            "retrieved_docs": docs,

            "memory_context": memories

        }

    # ----------------------
    # DEFAULT
    # ----------------------

    docs = retriever.search(
        query=query,
        query_embedding=query_embedding,
        top_k=3
    )

    return {

        "retrieved_docs": docs,

        "memory_context": []

    }