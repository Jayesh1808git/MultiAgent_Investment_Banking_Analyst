from rank_bm25 import BM25Okapi
import numpy as np

from backend.services.vector_services import VectorService
from retrieval.reranker import Reranker

vector_service = VectorService()
class HybridRetriever:

    def __init__(self):

        self.metadata = vector_service.metadata

        self.documents = [
            chunk["text"]
            for chunk in self.metadata
        ]

        tokenized_docs = [
            doc.lower().split()
            for doc in self.documents
        ]

        self.bm25 = BM25Okapi(
            tokenized_docs
        )

        self.reranker = Reranker()

    def search(
        self,
        query,
        query_embedding,
        top_k=5
    ):

        # VECTOR SEARCH
        vector_results = vector_service.search(
            query_embedding=query_embedding,
            top_k=10
        )

        # BM25 SEARCH
        tokenized_query = query.lower().split()

        scores = self.bm25.get_scores(
            tokenized_query
        )

        top_indices = np.argsort(scores)[::-1][:10]

        bm25_results = [
            self.metadata[idx]
            for idx in top_indices
        ]

        # MERGE RESULTS
        combined_results = []

        seen = set()

        for result in (
            bm25_results + vector_results
        ):

            chunk_id = result["chunk_id"]

            if chunk_id not in seen:

                combined_results.append(result)

                seen.add(chunk_id)

        # RERANK
        reranked = self.reranker.rerank(
            query,
            combined_results,
            top_k=top_k
        )

        return reranked