import faiss
import numpy as np
import pickle
import os

from backend.services.embedding_services import (
    EmbeddingService
)


class MemoryStore:

    def __init__(self):

        self.dimension = 768

        self.embedding_service = (
            EmbeddingService()
        )

        self.index_path = (
            "memory/memory.index"
        )

        self.meta_path = (
            "memory/memory.pkl"
        )

        if os.path.exists(self.index_path):

            self.index = faiss.read_index(
                self.index_path
            )

            with open(
                self.meta_path,
                "rb"
            ) as file:

                self.metadata = pickle.load(
                    file
                )

        else:

            self.index = faiss.IndexFlatL2(
                self.dimension
            )

            self.metadata = []

    def add_memory(
        self,
        memory_record
    ):

        text = f"""
Company:
{memory_record.get('company')}

Summary:
{memory_record.get('summary')}

Risks:
{memory_record.get('risks')}
"""

        embedding = (
            self.embedding_service
            .generate_embeddings(
                [text]
            )
        )

        self.index.add(embedding)

        self.metadata.append(
            memory_record
        )

        self.save()

    def search(
        self,
        query,
        top_k=3
    ):

        query_embedding = (
            self.embedding_service
            .generate_embeddings(
                [query]
            )
        )

        distances, indices = (
            self.index.search(
                query_embedding,
                top_k
            )
        )

        results = []

        for idx in indices[0]:

            if idx == -1:
                continue

            results.append(
                self.metadata[idx]
            )

        return results

    def save(self):

        faiss.write_index(
            self.index,
            self.index_path
        )

        with open(
            self.meta_path,
            "wb"
        ) as file:

            pickle.dump(
                self.metadata,
                file
            )