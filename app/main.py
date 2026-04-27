from fastapi import FastAPI, HTTPException, Header
from pydantic import BaseModel
import os

from app.rag.embeddings.bge_embedder import BGEEmbedder
from app.rag.retriever.search import search_similar
from app.rag.generator.llm_generator import LegalLLMGenerator

app = FastAPI()

# -----------------------------
# Load Models (once)
# -----------------------------
embedder = BGEEmbedder()
llm = LegalLLMGenerator()

# -----------------------------
# API Key (from env)
# -----------------------------
API_KEY = os.getenv("RAG_API_KEY", "dev_key")

# -----------------------------
# Request Schema
# -----------------------------
class QueryRequest(BaseModel):
    query: str

# -----------------------------
# Health Check
# -----------------------------
@app.get("/")
def health():
    return {"status": "Legal RAG service running"}

# -----------------------------
# Chat Endpoint
# -----------------------------
@app.post("/chat")
def chat(request: QueryRequest, x_api_key: str = Header(...)):
    try:
        if x_api_key != API_KEY:
            raise HTTPException(status_code=401, detail="Unauthorized")

        query = request.query.strip()

        if not query:
            raise HTTPException(status_code=400, detail="Query cannot be empty")

        # Step 1: Embed Query (improved)
        query_vector = embedder.embed_query(
            "Represent this legal query for retrieval: " + query
        )

        # Step 2: Retrieve Top-K
        results = search_similar(query_vector, top_k=10)

        if not results:
            return {
                "answer": "No relevant law found.",
                "sections_used": [],
                "confidence_score": 0.0
            }
        # Step 3: Contextual Re-Ranking
        query_lower = query.lower()

        if any(word in query_lower for word in ["threat", "blackmail", "extort"]):
            results = sorted(
                results,
                key=lambda r: (
                    "intimidation" in r.payload.get("section_title", "").lower()
                    or "extortion" in r.payload.get("section_title", "").lower()
                ),
                reverse=True
            )

        # Step 4: Select Top Chunk
        top_result = results[0]
        retrieved_chunks = [top_result.payload]

        # Step 5: Generate Answer
        answer = llm.generate(query, retrieved_chunks)

        # Step 6: Response
        return {
            "answer": answer,
            "sections_used": [top_result.payload.get("section_number")],
            "act": top_result.payload.get("act"),
            "confidence_score": float(top_result.score)
        }

    except HTTPException as e:
        raise e

    except Exception as e:
        return {"error": str(e)}