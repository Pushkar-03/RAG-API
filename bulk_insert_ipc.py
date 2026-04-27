import json
import uuid
from tqdm import tqdm
from app.rag.embeddings.bge_embedder import BGEEmbedder
from app.rag.qdrant.client import get_qdrant_client
from app.rag.qdrant.collection import COLLECTION_NAME

embedder = BGEEmbedder()
client = get_qdrant_client()

with open("data/structured/ipc_corpus.json", "r", encoding="utf-8") as f:
    chunks = json.load(f)

batch = []
batch_size = 20  # small batch for stability

for chunk in tqdm(chunks):
    vector = embedder.embed_document(chunk["content"])

    batch.append({
        "id": str(uuid.uuid4()),
        "vector": vector,
        "payload": chunk
    })

    if len(batch) == batch_size:
        client.upsert(collection_name=COLLECTION_NAME, points=batch)
        batch = []

if batch:
    client.upsert(collection_name=COLLECTION_NAME, points=batch)

print("Full IPC corpus inserted successfully.")