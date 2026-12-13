from pathlib import Path
from src.data_loader import load_dataset, records_to_documents
from src.embeddings import Embedder
from src.vector_store import FaissStore
from src.retriever import Retriever
from src.llm import generate_answer, FALLBACK

class DatasetChatbot:
    def __init__(self, dataset_path: str = "data/college_faq.csv",
                 threshold: float = 0.30, top_k: int = 3):
        df = load_dataset(dataset_path)
        self.documents = records_to_documents(df)
        self.embedder = Embedder()
        vectors = self.embedder.encode_documents(
            [doc["text"] for doc in self.documents]
        )
        self.store = FaissStore(vectors.shape[1])
        self.store.add(vectors, self.documents)
        self.retriever = Retriever(
            self.embedder, self.store, top_k=top_k, threshold=threshold
        )

    def ask(self, question: str):
        question = question.strip()
        if not question:
            return {"answer": "Please enter a question.", "sources": []}
        sources = self.retriever.retrieve(question)
        if not sources:
            return {"answer": FALLBACK, "sources": []}
        answer = generate_answer(question, sources)
        return {"answer": answer, "sources": sources}
