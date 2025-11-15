import pandas as pd
import json
from sklearn.cluster import KMeans

# Load logs
rows = []
with open('logs/interactions.log', 'r', encoding='utf-8') as f:
    for line in f:
        try:
            rows.append(json.loads(line))
        except:
            pass

df = pd.DataFrame(rows)

if df.empty:
    print("❌ No logs found! Interact with the app first.")
    exit()

# Convert to clicks count per button
counts = df['id'].value_counts().reset_index()
counts.columns = ['button', 'clicks']

# KMeans clustering
kmeans = KMeans(n_clusters=2, random_state=42)
counts['cluster'] = kmeans.fit_predict(counts[['clicks']])

# Identify high-risk cluster
high_cluster = counts.groupby('cluster')['clicks'].mean().idxmax()
counts['risk_level'] = counts['cluster'].apply(lambda x: 'High' if x == high_cluster else 'Low')

print("\n--- AI Test Case Prioritization ---")
print(counts[['button', 'clicks', 'risk_level']])
