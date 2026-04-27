import uuid
from app.rag.qdrant.client import get_qdrant_client
from app.rag.qdrant.collection import COLLECTION_NAME

def insert_document(vector, payload):
    client = get_qdrant_client()

    client.upsert(
        collection_name=COLLECTION_NAME,
        points=[
            {
                "id": str(uuid.uuid4()),
                "vector": vector,
                "payload": payload
            }
        ]
    )

    print("Document inserted successfully.")