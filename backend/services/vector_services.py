import faiss
import numpy as np
import pickle
import os

from backend.config import VECTOR_DB_PATH


class VectorService:

    def __init__(self):

        self.dimension = 768

        self.metadata_path = VECTOR_DB_PATH.replace(".index", ".pkl")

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

        print("TOTAL VECTORS:", self.index.ntotal)
        print("METADATA LENGTH:", len(self.metadata))

        if self.index.ntotal == 0:
            return []

        top_k = min(top_k * 3, self.index.ntotal)

        distances, indices = self.index.search(
            query_embedding,
            top_k
        )

        print("INDICES:", indices)

        results = []

        for idx in indices[0]:

            print("CURRENT IDX:", idx)

            if idx == -1:
                continue

            if idx < len(self.metadata):

                print("ADDING RESULT")

                results.append(self.metadata[idx])

        print("FINAL RESULTS:", len(results))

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