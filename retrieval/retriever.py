from backend.services.embedding_services import EmbeddingService
from backend.services.vector_services import VectorService


class Retriever:

    def __init__(self):

        self.embedding_service = EmbeddingService()
        self.vector_service = VectorService()

    def retrieve(self, query, top_k=5):

        embedding = self.embedding_service.generate_embeddings([query])

        return self.vector_service.search(
            embedding,
            top_k
        )