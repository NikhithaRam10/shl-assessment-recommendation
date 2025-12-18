import streamlit as st
import pandas as pd
from recommender import AssessmentRecommender

st.set_page_config(
    page_title="SHL Assessment Recommendation Engine",
    layout="wide"
)

st.title("🔍 SHL Assessment Recommendation Engine")
st.write(
    "Enter a job role or required skills to get the most relevant SHL assessments."
)

# Load recommender
recommender = AssessmentRecommender("data/shl_catalog.xlsx")

# Input box
user_input = st.text_input(
    "Job Role / Skills",
    placeholder="e.g. Data Analyst, Python, SQL, Machine Learning"
)

if st.button("Recommend Assessments"):
    if user_input.strip() == "":
        st.warning("Please enter a job role or skills.")
    else:
        results = recommender.recommend(user_input)

        if results.empty:
            st.info("No relevant assessments found.")
        else:
            st.success("Top Recommended Assessments")

            # Make URLs clickable
            results["Assessment_url"] = results["Assessment_url"].apply(
                lambda x: f"[Open Link]({x})"
            )

            st.markdown(
                results.to_markdown(index=False),
                unsafe_allow_html=True
            )
