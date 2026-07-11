from sentence_transformers import CrossEncoder
import torch

_shared_rerank_model = None

class Reranker:

    def __init__(self):
        global _shared_rerank_model
        if _shared_rerank_model is None:
            device = "cuda" if torch.cuda.is_available() else "cpu"
            _shared_rerank_model = CrossEncoder(
                "cross-encoder/ms-marco-MiniLM-L-6-v2",
                device=device
            )
        self.model = _shared_rerank_model

    def rerank(
        self,
        query,
        documents,
        top_k=5
    ):

        pairs = [
            [query, doc["text"]]
            for doc in documents
        ]

        scores = self.model.predict(pairs)

        ranked_results = sorted(
            zip(documents, scores),
            key=lambda x: x[1],
            reverse=True
        )

        return [
            item[0]
            for item in ranked_results[:top_k]
        ]