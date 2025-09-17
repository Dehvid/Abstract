import pandas as pd
from work import jobs
# Create DataFrame
df = pd.DataFrame(jobs)

# Fill missing location values
df["Location"] = df["Location"].replace("Location not found", "Lagos")

# Define columns you want to check for "not found"
critical_fields = ["Title", "Responsibilities", "Requirements"]

# Drop rows where any critical field contains "not found" (case-insensitive)
for col in critical_fields:
    df = df[~df[col].str.lower().str.contains("not found")]

# Also drop rows that are completely blank or only whitespace in Responsibilities/Requirements
df = df[(df["Responsibilities"].str.strip() != "") & (df["Requirements"].str.strip() != "")]

# Reset index
df.reset_index(drop=True, inplace=True)

# Save cleaned DataFrame
df.to_csv("myjobmag_lagos_cleaned.csv", index=False, encoding="utf-8")

print(f"\n Final clean: Saved {len(df)} complete job entries to 'myjobmag_lagos_cleaned.csv'")
