import pandas as pd
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

class SemanticRecommender:
    def __init__(self, data_path="data/shl_catalog.csv"):
        self.df = pd.read_csv(data_path)

        # choose text column
        self.text_col = "Query" if "Query" in self.df.columns else self.df.columns[0]

        self.texts = self.df[self.text_col].astype(str).tolist()

        self.model = SentenceTransformer("all-MiniLM-L6-v2")
        self.embeddings = self.model.encode(self.texts, show_progress_bar=True)

    def recommend(self, query, top_k=10):
        query_emb = self.model.encode([query])
        sims = cosine_similarity(query_emb, self.embeddings)[0]

        top_idx = np.argsort(sims)[::-1][:top_k]

        results = self.df.iloc[top_idx].copy()
        results["score"] = sims[top_idx]

        return results
