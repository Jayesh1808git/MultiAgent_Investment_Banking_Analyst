from sentence_transformers import SentenceTransformer
import numpy as np
import torch

_shared_model = None

class EmbeddingService:

    def __init__(self):
        global _shared_model
        if _shared_model is None:
            device = "cuda" if torch.cuda.is_available() else "cpu"
            _shared_model = SentenceTransformer(
                "BAAI/bge-base-en-v1.5",
                device=device
            )
        self.model = _shared_model

    def generate_embeddings(self, texts):

        embeddings = self.model.encode(
            texts,
            convert_to_numpy=True
        )

        return embeddings.astype("float32")