from app.rag.qdrant.client import get_qdrant_client
from app.rag.qdrant.collection import COLLECTION_NAME

def search_similar(vector, top_k=3):
    client = get_qdrant_client()

    results = client.query_points(
        collection_name=COLLECTION_NAME,
        query=vector,
        limit=top_k
    )

    return results.points