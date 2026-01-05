import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt

# Your production data
production_data = pd.DataFrame({
    'Region': ['USA', 'OAD', 'EUS', 'CHN', 'EML', 'EMA', 'LIC'],
    'Region_Type': ['Global North', 'Global North', 'Global North', 'Global South', 'Global South', 'Global South',
                    'Global South'],
    'AI_Value_Added_GDP': [16.3, 14.1, 12.9, 12.1, 8.7, 10.7, 11.9],
    'AIPI': [0.77, 0.73, 0.68, 0.64, 0.50, 0.50, 0.35],
    'AI_Exposure': [0.85, np.nan, 0.82, 0.58, 0.72, 0.72, 0.72],
    'Tradable_Sector_Exposure': [0.43, 0.36, 0.40, 0.30, 0.24, 0.18, 0.17],
    'Non_Tradable_Sector_Exposure': [0.67, 0.56, 0.60, 0.43, 0.46, 0.41, 0.47],
    'AI_Intensive_Sector_Exposure': [0.85, 0.77, 0.82, 0.58, 0.72, 0.72, 0.72]
})

# Fill missing AI_Exposure for OAD with mean
production_data['AI_Exposure'].fillna(production_data['AI_Exposure'].mean(), inplace=True)

# Select features for clustering
features = ['AI_Value_Added_GDP', 'AIPI', 'AI_Exposure', 'Tradable_Sector_Exposure',
            'Non_Tradable_Sector_Exposure', 'AI_Intensive_Sector_Exposure']
X = production_data[features]

# Standardize the data (CRITICAL for K-Means!)
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

print("=" * 60)
print("K-MEANS CLUSTERING ANALYSIS - TECH PRODUCTION DATA")
print("=" * 60)
print(f"\nDataset: {len(production_data)} regions")
print(f"Features: {len(features)}")
print(f"\nFeatures used:")
for i, feat in enumerate(features, 1):
    print(f"  {i}. {feat}")

# Test different k values (2 to 4 is realistic for 7 data points)
print("\n" + "=" * 60)
print("SILHOUETTE SCORES FOR DIFFERENT k VALUES")
print("=" * 60)

silhouette_scores = {}
for k in range(2, 5):
    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
    labels = kmeans.fit_predict(X_scaled)
    sil_score = silhouette_score(X_scaled, labels)
    silhouette_scores[k] = sil_score

    interpretation = ""
    if sil_score > 0.70:
        interpretation = "Strong structure ✓"
    elif sil_score > 0.50:
        interpretation = "Reasonable structure"
    elif sil_score > 0.25:
        interpretation = "Weak structure"
    else:
        interpretation = "Poor structure"

    print(f"\nk={k}: Silhouette Score = {sil_score:.3f} - {interpretation}")

# Find best k
best_k = max(silhouette_scores, key=silhouette_scores.get)
print(f"\n{'=' * 60}")
print(f"BEST k VALUE: {best_k} (Silhouette = {silhouette_scores[best_k]:.3f})")
print(f"{'=' * 60}")

# Final clustering with best k
kmeans_final = KMeans(n_clusters=best_k, random_state=42, n_init=10)
production_data['Cluster'] = kmeans_final.fit_predict(X_scaled)

# Add cluster names
if best_k == 2:
    cluster_names = {0: 'Tech Leaders', 1: 'Emerging Economies'}
elif best_k == 3:
    cluster_names = {0: 'Tech Leaders', 1: 'Fast Followers', 2: 'Pre-Digital'}
else:
    cluster_names = {i: f'Cluster {i + 1}' for i in range(best_k)}

production_data['Cluster_Name'] = production_data['Cluster'].map(cluster_names)

print(f"\nFINAL CLUSTERING RESULTS (k={best_k}):")
print("-" * 60)
result = production_data[
    ['Region', 'Region_Type', 'AIPI', 'AI_Value_Added_GDP', 'Cluster', 'Cluster_Name']].sort_values('Cluster')
print(result.to_string(index=False))

# Summary statistics by cluster
print(f"\n{'=' * 60}")
print("CLUSTER CHARACTERISTICS (Averages)")
print("=" * 60)
for cluster_id in sorted(production_data['Cluster'].unique()):
    cluster_data = production_data[production_data['Cluster'] == cluster_id]
    print(f"\n{cluster_names[cluster_id]} (n={len(cluster_data)}):")
    print(f"  Regions: {', '.join(cluster_data['Region'].tolist())}")
    print(f"  Avg AIPI: {cluster_data['AIPI'].mean():.3f}")
    print(f"  Avg AI Value Added: {cluster_data['AI_Value_Added_GDP'].mean():.2f}%")
    print(f"  Avg AI Exposure: {cluster_data['AI_Exposure'].mean():.3f}")

# Create visualization
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Plot 1: AIPI vs AI Value Added by Cluster
colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A']
for cluster_id in sorted(production_data['Cluster'].unique()):
    cluster_data = production_data[production_data['Cluster'] == cluster_id]
    axes[0].scatter(cluster_data['AIPI'], cluster_data['AI_Value_Added_GDP'],
                    s=200, alpha=0.6, c=colors[cluster_id],
                    label=cluster_names[cluster_id], edgecolors='black', linewidth=1.5)

    # Add region labels
    for _, row in cluster_data.iterrows():
        axes[0].annotate(row['Region'],
                         (row['AIPI'], row['AI_Value_Added_GDP']),
                         fontsize=9, ha='center', va='bottom')

axes[0].set_xlabel('AI Preparedness Index (AIPI)', fontsize=11, fontweight='bold')
axes[0].set_ylabel('AI Value Added to GDP (%)', fontsize=11, fontweight='bold')
axes[0].set_title(f'K-Means Clustering Results (k={best_k})', fontsize=13, fontweight='bold')
axes[0].legend(loc='best', frameon=True, shadow=True)
axes[0].grid(True, alpha=0.3)

# Plot 2: Silhouette Scores
k_values = list(silhouette_scores.keys())
scores = list(silhouette_scores.values())
bars = axes[1].bar(k_values, scores, color=['#4ECDC4', '#FF6B6B', '#45B7D1'],
                   alpha=0.7, edgecolor='black', linewidth=1.5)

# Highlight best k
best_idx = k_values.index(best_k)
bars[best_idx].set_color('#FFD93D')
bars[best_idx].set_edgecolor('red')
bars[best_idx].set_linewidth(2.5)

axes[1].set_xlabel('Number of Clusters (k)', fontsize=11, fontweight='bold')
axes[1].set_ylabel('Silhouette Score', fontsize=11, fontweight='bold')
axes[1].set_title('Silhouette Score by k Value', fontsize=13, fontweight='bold')
axes[1].set_xticks(k_values)
axes[1].axhline(y=0.5, color='green', linestyle='--', alpha=0.5, label='Good threshold (0.5)')
axes[1].axhline(y=0.25, color='orange', linestyle='--', alpha=0.5, label='Weak threshold (0.25)')
axes[1].legend(loc='best')
axes[1].grid(True, alpha=0.3, axis='y')

# Add score labels on bars
for i, (k, score) in enumerate(zip(k_values, scores)):
    axes[1].text(k, score + 0.02, f'{score:.3f}', ha='center', fontweight='bold')

plt.tight_layout()
plt.savefig('kmeans_clustering_analysis.png', dpi=300, bbox_inches='tight')
plt.show()

print("\n" + "=" * 60)
print("WHAT TO WRITE IN YOUR REPORT:")
print("=" * 60)
print(f"""
**K-Means Clustering Performance**
- **Optimal k**: {best_k} clusters (determined via silhouette analysis)
- **Silhouette Score**: {silhouette_scores[best_k]:.3f} - indicates {"strong" if silhouette_scores[best_k] > 0.5 else "reasonable"} cluster separation
- **Data Limitation**: Regional-level analysis (n=7) rather than country-level (n=174)

**Cluster Interpretation**:
""")
for cluster_id in sorted(production_data['Cluster'].unique()):
    cluster_data = production_data[production_data['Cluster'] == cluster_id]
    print(
        f"- **{cluster_names[cluster_id]}** ({', '.join(cluster_data['Region'].tolist())}): Avg AIPI = {cluster_data['AIPI'].mean():.2f}")