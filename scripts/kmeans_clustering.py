#!/usr/bin/env python
# coding: utf-8

# In[4]:


import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import os

# Create output directory if it doesn't exist
output_dir = 'results/3_k_means'
os.makedirs(output_dir, exist_ok=True)
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler


# In[5]:


data = pd.read_csv('data/lawsuit.csv')
data


# ## Dataset Description
# Dataset Features:
# Case Duration (Days): The duration (in days) for the case to be completed.
# Number of Witnesses: Number of witnesses heard during the case.
# Legal Fees (USD): Total legal fees incurred during the case (in USD).
# Number of Evidence Items: Number of pieces of evidence used in the case.
# Severity: Severity level of the case (1: Low, 2: Medium, 3: High).
# Outcome: Outcome of the case (0: Against, 1: In Favor).

# ## Task:
# Feature Selection: Decide which features to use for clustering.
# Determine Number of Clusters: Use techniques like the Elbow method to find the optimal cluster count.
# Clustering: Cluster the data using the K-Means algorithm.
# Visualize Results: Visualize and interpret the clustering results with appropriate charts.  

# In[ ]:


# Write the code here.



features_clustering = data.drop(columns=['Unnamed: 0', 'Outcome'])

scaler = StandardScaler()
feature_scaled = scaler.fit_transform(features_clustering)

feature_clustering_scaled = pd.DataFrame(feature_scaled, columns=features_clustering.columns)

inertia_list = []
for k in range(1, 11):
    kmeans = KMeans(n_clusters=k, random_state=42, n_init='auto')
    kmeans.fit(feature_scaled)
    inertia_list.append(kmeans.inertia_)

plt.figure(figsize=(12, 7))
plt.plot(range(1, 11), inertia_list, marker='o', linestyle='--')
plt.title('Elbow Method for Optimal Number of Clusters')
plt.xlabel('Number of Clusters (k)')
plt.ylabel('Inertia Value')
plt.xticks(range(1, 11))
plt.grid(True)
plt.savefig(os.path.join(output_dir, '01_elbow_method.png'))
# plt.show()

optimal_k = 3
kmeans_f = KMeans(n_clusters=optimal_k, random_state=42, n_init='auto')
cluster_labels = kmeans_f.fit_predict(feature_scaled)

features_with_clusters = features_clustering.copy()
features_with_clusters['Cluster'] = cluster_labels

plt.figure(figsize=(12, 7))

scatter = plt.scatter(features_with_clusters['Case Duration (Days)'],
                      features_with_clusters['Legal Fees (USD)'],
                      c=features_with_clusters['Cluster'], cmap='viridis', alpha=0.7)

centers_original_scale = scaler.inverse_transform(kmeans_f.cluster_centers_)

plt.scatter(centers_original_scale[:, 0], centers_original_scale[:, 2], s=250, c='red', marker='X',
            label='Cluster Centers', edgecolors='black')

plt.title('Case Clusters (K-Means)')
plt.xlabel('Case Duration (Days)')
plt.ylabel('Legal Fees (USD)')
plt.legend()
plt.grid(True)
plt.savefig(os.path.join(output_dir, '02_kmeans_clusters.png'))
# plt.show()




