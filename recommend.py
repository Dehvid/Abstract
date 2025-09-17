import pandas as pd
import numpy as np
import re
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import Normalizer

# Load the dataset
jobs_df = pd.read_csv("main_cleaned.csv")

# Fill empty values
jobs_df.fillna("", inplace=True)

# Combine relevant columns for text analysis
jobs_df["combined_text"] = jobs_df["Responsibilities"] + " " + jobs_df["Requirements"]

# Clean text
def clean_text(text):
    text = re.sub(r"[^a-zA-Z0-9 ]", "", text)
    text = text.lower()
    return text

jobs_df["combined_text"] = jobs_df["combined_text"].apply(clean_text)

# Vectorize the text
vectorizer = TfidfVectorizer(stop_words="english", max_features=1000)
x_tfidf = vectorizer.fit_transform(jobs_df["combined_text"])

# Normalize and cluster
normalizer = Normalizer()
x_normalized = normalizer.fit_transform(x_tfidf)

kmeans = KMeans(n_clusters=10, random_state=42)
kmeans.fit(x_normalized)
jobs_df['cluster'] = kmeans.labels_

# Save model and vectorizer
joblib.dump(kmeans, "kmeans_model.pkl")
joblib.dump(vectorizer, "vectorizer.pkl")
joblib.dump(jobs_df, "jobs_data.pkl")

# Recommendation function
def recommend_jobs_from_text(cv_text, top_n=5):
    cv_text = clean_text(cv_text)
    vectorizer = joblib.load("vectorizer.pkl")
    kmeans = joblib.load("kmeans_model.pkl")
    jobs_df = joblib.load("jobs_data.pkl")

    cv_vec = vectorizer.transform([cv_text])
    cv_vec_normalized = normalizer.transform(cv_vec)
    cluster = kmeans.predict(cv_vec_normalized)[0]

    # Filter jobs from the same cluster
    cluster_jobs = jobs_df[jobs_df.cluster == cluster].copy()
    cluster_vecs = vectorizer.transform(cluster_jobs["combined_text"])

    # Rank by cosine similarity
    similarities = cosine_similarity(cv_vec, cluster_vecs).flatten()
    cluster_jobs["similarity"] = similarities
    top_jobs = cluster_jobs.sort_values("similarity", ascending=False).head(top_n)

    return top_jobs[["Title", "Responsibilities", "Requirements"]]

# Example usage (you can delete this part in production)
if __name__ == "__main__":
    dummy_cv = "Experienced logistics coordinator with background in warehouse and inventory control. Proficient in transport planning and documentation."
    recommendations = recommend_jobs_from_text(dummy_cv)
    print(recommendations)
