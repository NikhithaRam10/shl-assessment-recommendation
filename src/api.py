from fastapi import FastAPI
from src.embedding_recommender import SemanticRecommender


app = FastAPI(title="SHL Assessment Recommendation API")

recommender = SemanticRecommender()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/recommend")
def recommend(payload: dict):
    query = payload.get("query", "")
    results = recommender.recommend(query, top_k=10)

    return {
        "query": query,
        "recommendations": results.to_dict(orient="records")
    }
