from app.rag.embeddings.bge_embedder import BGEEmbedder

embedder = BGEEmbedder()

text = "Section 420 IPC - Cheating and dishonestly inducing delivery of property."

vector = embedder.embed_document(text)

print("Vector length:", len(vector))