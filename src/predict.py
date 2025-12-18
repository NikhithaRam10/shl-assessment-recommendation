import pandas as pd
from embedding_recommender import SemanticRecommender


recommender = SemanticRecommender()

queries = [
    "Data Analyst with Python and SQL skills",
    "Software Developer with Java experience",
    "Leadership and cognitive ability assessment"
]

rows = []

for q in queries:
    results = recommender.recommend(q, top_k=5)
    for _, row in results.iterrows():
        rows.append({
            "Query": q,
            "Assessment_url": row.get("Assessment_url", ""),
            "Score": row.get("score", 0)
        })

df = pd.DataFrame(rows)
df.to_csv("submission.csv", index=False)

print("submission.csv generated successfully")
