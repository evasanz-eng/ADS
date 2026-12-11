
import networkx as nx
import matplotlib.pyplot as plt
from example import G

# ----------------------------------
# CLUSTERING COEFFICIENT
# ----------------------------------

# The clustering coefficient measures if the neighbours a node is connected to are also connected between each other.
#    The average clustering coefficient is calculated by averaging the local coefficients across all nodes in the network.
#    The coefficient ranges between 0 and 1. A value of 0 indicates that none of a node's neighbours are connected to each other, whereas a value of 1 indicates that all its neighbours are interconnected.

#  The objective of using this metric is to analyze the extent of local connectivity and determine if the network contains tightly interconnected groups.

#  In this scenario, this represents wether some organisms of butterfly are all similar (connected) or it is less local.
#    If the clustering coefficient is high, it shows a similar connectivity patterns between species, possibly emaning biological ressemblance.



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

# Get unique IDs
node_ids = [str(node) for node, coefficient in top_10]
coefficients = [coefficient for node, coefficient in top_10]

plt.figure(figsize=(9, 5))

plt.barh(node_ids, coefficients, edgecolor="black")

plt.xlabel("Clustering coefficient")
plt.ylabel("Node ID")
plt.title("Top 10 nodes by clustering coefficient")

# Show highest value at the top
plt.gca().invert_yaxis()

plt.xlim(0, 1)
plt.tight_layout()
plt.show()

#Clustering coefficient statistics
#----------------------------------
#Average clustering coefficient: 0.5954
#Maximum clustering coefficient: 0.9303
#Minimum clustering coefficient: 0.3728

#Top 10 organisms by clustering coefficient
#0.015727: 0.9303
#0.034699: 0.9132
#0.065361: 0.9034
#0.436401: 0.8899
#0.509266: 0.8820
#0.174339: 0.8510
#0.082452: 0.8468
#0.300119: 0.8454
#0.854803: 0.8390
#0.076795: 0.8369

# Analysis of results:
# On average, the neighbours are highly connected with each other, instead of having isolated neighbours. 
# The range between highest and lowest clustering coefficient is relatively low, which indicated that most nodes (organisms) have the same pattern of connectivity.
# We don't expect to find a few highly clustered organisms but rather a uniform network.  
