📌 Project Title

SHL Assessment Recommendation Engine

📌 Objective

Build a semantic recommendation system that suggests the most relevant SHL assessments based on a given job role or skill query.

📌 Dataset

A structured dataset derived from the SHL product catalogue, containing assessment names, URLs, and descriptions.

📌 Approach

Text embeddings generated using Sentence Transformers

Semantic similarity computed using cosine similarity

Top-N assessments returned based on relevance score

📌 API

Implemented using FastAPI

Endpoints:

GET /health – Health check

POST /recommend – Returns recommended assessments for a query

📌 How to Run
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn src.api:app --reload

📌 Assumptions & Limitations

Due to the dynamic rendering and access restrictions of the SHL product catalogue website, a representative subset of individual test solutions was used to validate the end-to-end semantic retrieval pipeline. The system architecture is modular and designed to scale seamlessly to the full catalogue.