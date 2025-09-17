import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

# Load your CSV 
df = pd.read_csv("visuals.csv")

# Simulate 'date_posted'
dates = pd.Series(pd.date_range(end=pd.Timestamp.today(), periods=len(df), freq='D'))
shuffled_dates = dates.sample(frac=1, random_state=42).reset_index(drop=True)
df['date_posted'] = shuffled_dates

# Extract job title
df['job_title'] = df['Title'].astype(str).apply(lambda x: x.split(' at ')[0].strip().lower())

# Create 'month' column for time grouping
df['month'] = pd.to_datetime(df['date_posted']).dt.to_period('M').dt.to_timestamp()

# Group and count by job title per month 
job_trend = df.groupby(['month', 'job_title']).size().reset_index(name='count')

# Find top N job titles overall
top_titles = job_trend['job_title'].value_counts().head(5).index.tolist()
filtered_trend = job_trend[job_trend['job_title'].isin(top_titles)]

# Plot trend
plt.figure(figsize=(12, 6))
sns.barplot(data=filtered_trend, x='month', y='count', hue='job_title')

plt.title("Top Job Title Trends Over Time")
plt.xlabel("Month")
plt.ylabel("Number of Listings")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
