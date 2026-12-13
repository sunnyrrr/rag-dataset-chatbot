import faiss
import numpy as np

class FaissStore:
    """FAISS inner-product index; vectors are normalized for cosine similarity."""
    def __init__(self, dimension: int):
        self.index = faiss.IndexFlatIP(dimension)
        self.documents = []

    def add(self, embeddings: np.ndarray, documents: list[dict]):
        if len(embeddings) != len(documents):
            raise ValueError("Embedding/document count mismatch.")
        self.index.add(np.asarray(embeddings, dtype="float32"))
        self.documents.extend(documents)

    def search(self, query_embedding: np.ndarray, top_k: int = 3):
        if self.index.ntotal == 0:
            return []
        k = min(top_k, self.index.ntotal)
        scores, indices = self.index.search(
            np.asarray(query_embedding, dtype="float32"), k
        )
        results = []
        for score, idx in zip(scores[0], indices[0]):
            if idx >= 0:
                item = dict(self.documents[int(idx)])
                item["score"] = float(score)
                results.append(item)
        return results
