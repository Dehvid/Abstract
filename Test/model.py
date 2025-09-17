import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load and clean data
df = pd.read_csv("main_cleaned.csv")
df.dropna(subset=["Title", "Responsibilities"], inplace=True)
df['Location'].replace("Location not found", "Lagos", inplace=True)

# Optional: fill other missing columns
if 'Requirements' in df.columns:
    df['Requirements'].fillna("", inplace=True)
else:
    df['Requirements'] = ""

# 2. Combine relevant columns into one text feature
df["job_text"] = df["Title"] + " " + df["Responsibilities"] + " " + df["Requirements"]

# 3. Vectorize the combined text
vectorizer = TfidfVectorizer(stop_words='english', max_df=0.9)
X = vectorizer.fit_transform(df["job_text"])

# 4. Apply KMeans Clustering
k = 10
kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
df["Cluster"] = kmeans.fit_predict(X)

# 5. Show top terms per cluster
terms = vectorizer.get_feature_names_out()
order_centroids = kmeans.cluster_centers_.argsort()[:, ::-1]

for i in range(k):
    print(f"\nCluster {i} top terms:")
    print(", ".join([terms[ind] for ind in order_centroids[i, :10]]))

# 6. Save clustered data
df.to_csv("clustered_jobs.csv", index=False)
print("\n✅ Done! Saved clustered jobs to 'clustered_jobs.csv'")



# # Optional: Visualize cluster sizes
# plt.figure(figsize=(8,5))
# sns.countplot(data=df, x="Cluster")
# plt.title("Job Cluster Distribution")
# plt.xlabel("Cluster")
# plt.ylabel("Number of Jobs")
# plt.xticks(rotation=45)
# plt.tight_layout()
# plt.show()
