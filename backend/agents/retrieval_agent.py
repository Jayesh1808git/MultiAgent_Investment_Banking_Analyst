from retrieval.hybrid_retriever import (
    HybridRetriever
)

from backend.services.embedding_services import (
    EmbeddingService
)

retriever = HybridRetriever()

embedding_service = EmbeddingService()


def retrieval_agent(state):

    query = state["query"]

    query_embedding = (
        embedding_service.generate_embeddings(
            [query]
        )
    )

    docs = retriever.search(
        query=query,
        query_embedding=query_embedding,
        top_k=5
    )

    return {
        "retrieved_docs": docs
    }   