from app.rag.embeddings.bge_embedder import BGEEmbedder
from app.rag.qdrant.insert import insert_document
from app.rag.retriever.search import search_similar

# Initialize embedder
embedder = BGEEmbedder()

# Step 1: Embed legal section
legal_text = """
Section 420 IPC - Cheating and dishonestly inducing delivery of property.
Whoever cheats and thereby dishonestly induces delivery of property shall be punished.
"""

vector = embedder.embed_document(legal_text)

# Step 2: Insert into Qdrant
payload = {
    "tenant_id": "public",
    "source_type": "bare_act",
    "act": "IPC",
    "section_number": "420",
    "chapter": "XVII",
    "document_type": "section",
    "year": 1860
}

insert_document(vector, payload)

# Step 3: Embed user query
query = "Someone tricked me and took my money."
query_vector = embedder.embed_query(query)

# Step 4: Search
results = search_similar(query_vector)

print("\nRetrieved Results:\n")
for r in results:
    print("Score:", r.score)
    print("Payload:", r.payload)
    print("--------")