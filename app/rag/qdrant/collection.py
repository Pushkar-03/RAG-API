from qdrant_client.models import VectorParams, Distance
from app.rag.qdrant.client import get_qdrant_client

COLLECTION_NAME = "legal_knowledge_base"

def create_collection():
    client = get_qdrant_client()

    collections = client.get_collections().collections
    existing = [c.name for c in collections]

    if COLLECTION_NAME not in existing:
        client.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=VectorParams(
                size=1024,
                distance=Distance.COSINE
            )
        )
        print("Collection created.")
    else:
        print("Collection already exists.")