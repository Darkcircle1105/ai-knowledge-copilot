from app.rag.embedder import Embedder
from app.database.qdrant_store import QdrantStore


def simple_chunk_text(text: str, chunk_size: int = 200) -> list[str]:
    text = text.strip()
    return [
        text[i:i + chunk_size]
        for i in range(0, len(text), chunk_size)
        if text[i:i + chunk_size].strip()
    ]


class RetrieverService:
    def __init__(self):
        self.embedder = Embedder()
        self.store = QdrantStore()

    def index_document(self, text: str, source: str = "manual_input") -> list[str]:
        chunks = simple_chunk_text(text)
        vectors = self.embedder.encode(chunks)
        self.store.add_documents(chunks, vectors, source=source)
        return chunks

    def retrieve(self, question: str, top_k: int = 3) -> list[dict]:
        query_vector = self.embedder.encode_query(question)
        return self.store.search(query_vector, limit=top_k)