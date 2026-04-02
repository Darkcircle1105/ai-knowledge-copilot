from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct


class QdrantStore:
    def __init__(self, collection_name: str = "knowledge_base", vector_size: int = 384):
        self.collection_name = collection_name
        self.client = QdrantClient(":memory:")

        self.client.recreate_collection(
            collection_name=self.collection_name,
            vectors_config=VectorParams(size=vector_size, distance=Distance.COSINE),
        )

        self.next_id = 0

    def add_documents(
        self,
        texts: list[str],
        vectors: list[list[float]],
        source: str = "manual_input",
    ) -> None:
        points = []
        for local_chunk_id, (text, vector) in enumerate(zip(texts, vectors)):
            points.append(
                PointStruct(
                    id=self.next_id,
                    vector=vector,
                    payload={
                        "text": text,
                        "source": source,
                        "chunk_id": local_chunk_id,
                    },
                )
            )
            self.next_id += 1

        self.client.upsert(
            collection_name=self.collection_name,
            points=points,
        )

    def search(self, query_vector: list[float], limit: int = 3) -> list[dict]:
        results = self.client.query_points(
            collection_name=self.collection_name,
            query=query_vector,
            limit=limit,
        ).points

        return [
            {
                "text": item.payload["text"],
                "source": item.payload.get("source", "unknown"),
                "chunk_id": item.payload.get("chunk_id", -1),
            }
            for item in results
        ]