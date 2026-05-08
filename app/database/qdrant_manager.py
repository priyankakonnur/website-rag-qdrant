from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, Distance


class QdrantManager:

    def __init__(self, host, port):

        self.client = QdrantClient(
            host=host,
            port=port
        )

    def create_collection(self, collection_name):

        collections = self.client.get_collections().collections

        existing = [c.name for c in collections]

        if collection_name not in existing:

            self.client.create_collection(
                collection_name=collection_name,
                vectors_config=VectorParams(
                    size=768,
                    distance=Distance.COSINE
                )
            )

    def insert_data(
        self,
        collection_name,
        chunks,
        embeddings
    ):

        points = []

        for idx, (chunk, embedding) in enumerate(zip(chunks, embeddings)):

            points.append({
                "id": idx,
                "vector": embedding,
                "payload": {
                    "text": chunk
                }
            })

        self.client.upsert(
            collection_name=collection_name,
            points=points
        )

    def search(
        self,
        collection_name,
        query_embedding,
        top_k
    ):

        results = self.client.query_points(
            collection_name=collection_name,
            query=query_embedding,
            limit=top_k
        )

        return results.points