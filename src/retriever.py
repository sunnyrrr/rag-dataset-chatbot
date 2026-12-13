class Retriever:
    def __init__(self, embedder, vector_store, top_k: int = 3, threshold: float = 0.30):
        self.embedder = embedder
        self.vector_store = vector_store
        self.top_k = top_k
        self.threshold = threshold

    def retrieve(self, question: str):
        query_vector = self.embedder.encode_query(question)
        results = self.vector_store.search(query_vector, self.top_k)
        # For normalized vectors with IndexFlatIP, score is cosine similarity.
        if not results or results[0]["score"] < self.threshold:
            return []
        return [r for r in results if r["score"] >= self.threshold]
