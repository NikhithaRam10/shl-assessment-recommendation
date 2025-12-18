from embedding_recommender import SemanticRecommender

rec = SemanticRecommender()
res = rec.recommend("Looking for a data analyst with Python and SQL skills")

print(res[["Query", "score"]].head())
