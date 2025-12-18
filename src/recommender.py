import pandas as pd

class AssessmentRecommender:
    def __init__(self, data_path):
        # Load Excel using openpyxl
        self.df = pd.read_excel(data_path, engine="openpyxl")
        self.clean_data()

    def clean_data(self):
        # Fill missing values
        self.df.fillna("", inplace=True)

        # Lowercase Query column for matching
        self.df["query_lower"] = self.df["Query"].str.lower()

    def recommend(self, user_input, top_n=5):
        """
        user_input: string (job role / skill / query)
        """
        input_lower = user_input.lower()
        scores = []

        for _, row in self.df.iterrows():
            score = 0
            reason = []

            # Simple matching: if user input appears in Query
            if input_lower in row["query_lower"]:
                score += 2
                reason.append(f"Exact match in Query")

            # Partial match: any keyword in user input
            for word in input_lower.split():
                if word in row["query_lower"]:
                    score += 1
                    reason.append(f"Matches keyword '{word}'")

            scores.append((score, "; ".join(reason) if reason else "No strong match"))

        # Add scores and reasons to dataframe
        self.df["score"] = [s[0] for s in scores]
        self.df["reason"] = [s[1] for s in scores]

        # Sort and return top N
        recommendations = (
            self.df.sort_values(by="score", ascending=False)
            .head(top_n)
            [["Query", "Assessment_url", "score", "reason"]]
        )

        return recommendations


if __name__ == "__main__":
    recommender = AssessmentRecommender("data/shl_catalog.xlsx")

    # Example user input
    user_input = "Data Analysis Python SQL"

    results = recommender.recommend(user_input)
    print("\nRecommended Assessments:\n")
    print(results)
