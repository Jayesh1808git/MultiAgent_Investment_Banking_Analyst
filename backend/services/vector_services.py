import faiss
import numpy as np
import pickle
import os

from backend.config import VECTOR_DB_PATH


class VectorService:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if not cls._instance:
            cls._instance = super(VectorService, cls).__new__(cls, *args, **kwargs)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self):
        if getattr(self, "_initialized", False):
            return
        self.dimension = 768
        self.metadata_path = VECTOR_DB_PATH.replace(".index", ".pkl")
        self.reload()
        self._initialized = True

    def reload(self):
        if os.path.exists(VECTOR_DB_PATH):
            self.index = faiss.read_index(VECTOR_DB_PATH)
            with open(self.metadata_path, "rb") as file:
                self.metadata = pickle.load(file)
        else:
            self.index = faiss.IndexFlatL2(self.dimension)
            self.metadata = []

    def add_embeddings(self, embeddings, chunks):

        self.index.add(embeddings)

        self.metadata.extend(chunks)

        self.save()
    def search(self, query_embedding, top_k=5):


        if self.index.ntotal == 0:
            return []

        top_k = min(top_k * 3, self.index.ntotal)

        distances, indices = self.index.search(
            query_embedding,
            top_k
        )


        results = []

        for idx in indices[0]:

            if idx == -1:
                continue

            if idx < len(self.metadata):


                results.append(self.metadata[idx])



        results.sort(
            key=lambda x: (
                x.get("type", "text") != "table_row"
            )
        )

        return results[:5]

    def save(self):

        faiss.write_index(self.index, VECTOR_DB_PATH)

        with open(self.metadata_path, "wb") as file:
            pickle.dump(self.metadata, file)