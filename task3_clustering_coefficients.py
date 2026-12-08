
import networkx as nx
import matplotlib.pyplot as plt
from example import G

# ----------------------------------
# CLUSTERING COEFFICIENT
# ----------------------------------

# Calculate the local clustering coefficient for each node
clustering = nx.clustering(G, weight=None)

# Calculate the average clustering coefficient
avg_clustering = nx.average_clustering(G, weight=None)

# Print summary statistics
print("Clustering coefficient statistics")
print("----------------------------------")
print(f"Average clustering coefficient: {avg_clustering:.4f}")
print(f"Maximum clustering coefficient: {max(clustering.values()):.4f}")
print(f"Minimum clustering coefficient: {min(clustering.values()):.4f}")

# Get the clustering coefficient values
values = list(clustering.values())

# ----------------------------------
# GRAPH 1: HISTOGRAM
# ----------------------------------

plt.figure(figsize=(8, 5))
plt.hist(values, bins=20, edgecolor="black")

plt.axvline(
    avg_clustering,
    linestyle="--",
    label=f"Mean = {avg_clustering:.4f}"
)

plt.xlabel("Clustering coefficient")
plt.ylabel("Number of nodes")
plt.title("Distribution of clustering coefficients")
plt.legend()
plt.tight_layout()
plt.show()


# ----------------------------------
# GRAPH 2: BOXPLOT
# ----------------------------------

plt.figure(figsize=(7, 4))
plt.boxplot(values, vert=False)

plt.xlabel("Clustering coefficient")
plt.title("Clustering coefficient variation between nodes")
plt.tight_layout()
plt.show()


# ----------------------------------
# GRAPH 3: TOP 10 NODES
# ----------------------------------

# Sort nodes by clustering coefficient
sorted_clustering = sorted(
    clustering.items(),
    key=lambda x: x[1],
    reverse=True
)

top_10 = sorted_clustering[:10]

# Get node labels and coefficient values
labels = [
    str(G.nodes[node].get("label", node))
    for node, coefficient in top_10
]

coefficients = [
    coefficient
    for node, coefficient in top_10
]

plt.figure(figsize=(10, 5))
plt.bar(labels, coefficients, edgecolor="black")

plt.xlabel("Node")
plt.ylabel("Clustering coefficient")
plt.title("Top 10 nodes by clustering coefficient")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()
