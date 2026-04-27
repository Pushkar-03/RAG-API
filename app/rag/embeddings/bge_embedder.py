from sentence_transformers import SentenceTransformer
import torch
import numpy as np

class BGEEmbedder:
    def __init__(self):
        self.model = SentenceTransformer("BAAI/bge-large-en-v1.5")

    def embed_document(self, text: str):
        instruction = "Represent this legal section for retrieval: "
        embedding = self.model.encode(
            instruction + text,
            normalize_embeddings=True
        )
        return embedding.tolist()

    def embed_query(self, query: str):
        instruction = "Represent this citizen legal question for retrieving relevant Indian law: "
        embedding = self.model.encode(
            instruction + query,
            normalize_embeddings=True
        )
        return embedding.tolist()