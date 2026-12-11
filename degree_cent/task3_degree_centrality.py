
import networkx as nx
import pandas as pd
import matplotlib.pyplot as plt
import os

weights_file = r"C:\Users\Usuario\Desktop\ADS\ADS Project\SS-Butterfly_weights.tsv\SS-Butterfly_weights.tsv"
labels_file = r"C:\Users\Usuario\Desktop\ADS\ADS Project\SS-Butterfly_labels.tsv\SS-Butterfly_labels.tsv"

if not os.path.isfile(weights_file):
    raise FileNotFoundError("The weights file was not found. Check its location.")

if not os.path.isfile(labels_file):
    raise FileNotFoundError("The labels file was not found. Check its location.")

G = nx.read_edgelist(
    weights_file,
    delimiter="\t",
    nodetype=str,
    data=(("weight", float),)
)

labels = pd.read_csv(
    labels_file,
    sep="\t",
    header=None,
    names=["node", "label"],
    dtype=str
)

nx.set_node_attributes(
    G,
    dict(zip(labels["node"], labels["label"])),
    "label"
)


#### TASK 3: DEGREE CENTRALITY ####

# 1. Explain the metric
# Degree centrality measures how many connections each node has.
# It is calculated by dividing the number of connections of a node
# by the maximum possible number of connections in the network.
# Its values range from 0 to 1.

# 2. Objective and computational characteristics
# The objective is to identify the most connected butterfly images.
# It is a simple and computationally efficient metric.
# Its calculation has a time complexity of O(V + E), where V is
# the number of nodes and E is the number of edges.
# It is important to note that degree centrality counts connections
# and does not consider the weights of the edges.

# 3. Why did we choose this metric?
# We chose degree centrality because our network represents visual
# similarities between butterfly images.
# This metric allows us to identify which images are connected
# to the largest number of other butterflies.
# It is useful for understanding which individuals share visual
# characteristics with many other images in the network.


# 4. Apply the metric to the dataset

degree_centrality = nx.degree_centrality(G)

average = sum(degree_centrality.values()) / len(degree_centrality)
maximum = max(degree_centrality.values())
minimum = min(degree_centrality.values())

sorted_degree_centrality = sorted(
    degree_centrality.items(),
    key=lambda x: x[1],
    reverse=True
)


# 5. Interpret the results
# The network contains 832 nodes and 86,528 edges.
# The average degree centrality is 0.2503.
# The maximum degree centrality is 0.6378.
# The minimum degree centrality is 0.0397.
#
# The top 10 butterflies belong to species 3, 5, 7, 9 and 10.
# Species 3 and 5 appear three times each, species 7 appears twice,
# and species 9 and 10 appear once each.
#
# From a graph perspective, these nodes have more connections
# than most other nodes in the network.
# From a biological perspective, these images share visual
# similarities with a larger number of other butterfly images.
# However, this does not mean that these species are more important,
# only that these particular images have more connections.


# FIGURE 1: DEGREE DISTRIBUTION

degrees = [d for node, d in G.degree()]

plt.figure(figsize=(9, 6))
plt.hist(degrees, bins=30, edgecolor="black")

plt.xlabel("Degree")
plt.ylabel("Number of butterflies")
plt.title("Figure 1. Degree Distribution")

plt.tight_layout()
plt.savefig("Figure_1_Degree_Distribution.png", dpi=300)
plt.show()


# FIGURE 2: TOP 10 BUTTERFLIES

top10 = sorted_degree_centrality[:10]

names = [
    node + " (" + G.nodes[node].get("label", "Unknown") + ")"
    for node, centrality in top10
]

values = [centrality for node, centrality in top10]

plt.figure(figsize=(11, 7))
plt.barh(names[::-1], values[::-1], edgecolor="black")

plt.xlabel("Degree Centrality")
plt.ylabel("Butterfly")
plt.title("Figure 2. Top 10 Butterflies by Degree Centrality")

plt.tight_layout()
plt.savefig("Figure_2_Top_10_Degree_Centrality.png", dpi=300)
plt.show()

