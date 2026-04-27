from app.rag.qdrant.client import get_qdrant_client
from app.rag.qdrant.collection import COLLECTION_NAME

client = get_qdrant_client()
client.delete_collection(COLLECTION_NAME)
print("Collection deleted.")