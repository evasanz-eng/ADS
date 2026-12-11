# Betweeness Centrality
# Biological question: which individual butterflies act as bridges between groups?
# For example which ones look similar to more than one species. 
# Identifying them shows which species are hardest to tell apart.

# We have seen that the network has real community structure, so there are bridging nodes and we can interpret them.
# They could be atypical individuals, species that have similar wing patterns, or images that a classifier would likely confuse.

import networkx as nx
import pandas as pd
import matplotlib.pyplot as plt
from networkx.algorithms import community
from sklearn.metrics import normalized_mutual_info_score as nmi
from sklearn.metrics import adjusted_rand_score as ari
import numpy as np
import matplotlib.pyplot as plt

# We load graph and species labels
G = nx.read_edgelist("SS-Butterfly_weights.tsv", delimiter="\t",
                     nodetype=str, data=(("weight", float),))
labels = pd.read_csv("SS-Butterfly_labels.tsv", sep="\t", header=None,
                     names=["node", "label"], dtype=str)
nx.set_node_attributes(G, dict(zip(labels["node"], labels["label"])), "label")
nodes = list(G.nodes())

# Here we use unweighted betweenness for the analysis
bc = nx.betweenness_centrality(G, weight=None, normalized=True)

# Louvain communities, compared with the real species
louvain = community.louvain_communities(G, weight="weight", seed=42)
node2comm = {n: i for i, c in enumerate(louvain) for n in c}
species = [G.nodes[n]["label"] for n in nodes]
comm = [node2comm[n] for n in nodes]
print(f"Louvain: {len(louvain)} communities")
print(f"NMI = {nmi(species, comm):.3f}   ARI = {ari(species, comm):.3f}")

# Louvain: 7 communities
# NMI = 0.730   ARI = 0.585

# Share of each node's neighbours that belong to another species
def outside_species(n):
    nb = list(G.neighbors(n))
    return sum(G.nodes[m]["label"] != G.nodes[n]["label"] for m in nb) / len(nb)

# Results table
df = pd.DataFrame({
    "node": nodes,
    "species": species,
    "community": comm,
    "degree": [G.degree(n) for n in nodes],
    "betweenness": [bc[n] for n in nodes],
    "outside_species": [outside_species(n) for n in nodes],
}).sort_values("betweenness", ascending=False).reset_index(drop=True)
df.to_csv("betweenness_results.csv", index=False)

print("\nTop 15 butterflies by betweenness:")
print(df.head(15).to_string(index=False))


# Top 15 butterflies by betweenness:
# node species  community  degree  betweenness  outside_species
# 234       3          4     416     0.017347         0.913462
# 638       8          1     435     0.011211         0.898851
#  64       1          1     397     0.010346         0.894207
# 178       3          2     456     0.009923         0.896930
# 571       7          0     434     0.009639         0.838710
# 221       3          2     447     0.008986         0.868009
# 829      10          3     530     0.008680         0.850943
# 601       7          2     470     0.007809         0.895745
#  71       1          0     306     0.006907         0.777778
# 235       3          4     414     0.006176         0.910628
# 547       7          2     471     0.006016         0.874735
#  32       1          0     283     0.005622         0.773852
# 361       5          3     461     0.005596         0.819957
# 374       5          3     495     0.005555         0.832323
# 424       6          5     425     0.005405         0.821176


print("\nSpearman correlation with betweenness:")
for col in ["degree", "outside_species"]:
    print(f"  {col}: {df['betweenness'].corr(df[col], method='spearman'):.3f}")

# Spearman correlation with betweenness:
  # degree: 0.763
  # outside_species: 0.786

print("\nMean betweenness by species:")
print(df.groupby("species")["betweenness"].mean().sort_values(ascending=False))

# Mean betweenness by species:
# species
# 3     0.002020
# 5     0.001229
# 7     0.001029
# 9     0.001011
# 10    0.000959
# 8     0.000934
# 2     0.000847
# 1     0.000822
# 6     0.000696
# 4     0.000497

top5 = df.head(int(0.05 * len(df)))
print("\nSpecies of the top 5% nodes:")
print(top5["species"].value_counts())

# Species of the top 5% nodes:
# species
# 3     11
# 2      6
# 7      5
# 5      5
# 1      4
# 9      3
# 8      3
# 10     2
# 6      2

print("\nSpecies x community table:")
print(pd.crosstab(df["community"], df["species"]))

# Species x community table:
# species     1  10   2   3   4   5   6   7   8   9
# community
# 0          70   0   0   0   0   0   0   1   0   0
# 1          12   3   0   0   6   5   5   4  54   3
# 2           0   1  11  58   2   2   0  79   0   7
# 3           0  79   0   0   0  80   0   4   0   7
# 4           0   0  82   2   0   0   0   0   0   0
# 5           0   1   0   1   0   0  95   1   1  73
# 6           0   0   0   0  82   1   0   0   0   0

# Plots
plt.figure(figsize=(6, 4))
plt.scatter(df["degree"], df["betweenness"], s=10, alpha=0.6)
plt.xlabel("Degree")
plt.ylabel("Betweenness")
plt.title("Betweenness vs degree")
plt.tight_layout()
plt.savefig("betweenness_vs_degree.png", dpi=200)

fig, ax = plt.subplots(figsize=(8, 4))
df.boxplot(column="betweenness", by="species", grid=False, ax=ax)
fig.suptitle("")
ax.set_title("Betweenness by species")
ax.set_ylabel("Betweenness")
fig.tight_layout()
fig.savefig("betweenness_by_species.png", dpi=200)

# similar butterflies are placed closer together
pos = nx.spring_layout(G, weight="weight", seed=42, k=0.15)

# Node size = betweenness, colour = species
sizes = [20 + 6000 * bc[n] for n in nodes]
species_codes = pd.factorize(pd.Series(species))[0]

# The graph has ~86k edges, so draw only a random sample of them
edges = list(G.edges())
rng = np.random.default_rng(42)
idx = rng.choice(len(edges), size=5000, replace=False)
sampled_edges = [edges[i] for i in idx]

plt.figure(figsize=(9, 9))
nx.draw_networkx_edges(G, pos, edgelist=sampled_edges, alpha=0.03, width=0.3)
nx.draw_networkx_nodes(G, pos, nodelist=nodes, node_size=sizes,
                       node_color=species_codes, cmap="tab10",
                       alpha=0.85, linewidths=0)

# Label the 10 butterflies with the highest betweenness
top10 = df["node"].head(10).tolist()
nx.draw_networkx_labels(G, pos, labels={n: n for n in top10}, font_size=7)

plt.title("Butterfly network: size = betweenness, colour = species")
plt.axis("off")
plt.tight_layout()
plt.savefig("betweenness_network.png", dpi=200)
plt.show()



# What we have obtain is that Louvain recovers the species well but some merge.
# From the table, community 0 is mostly species 1, community 4 is species 2, community 6 is species 4, and community 1 is mostly species 8.
# The merges are: 3 and 7 (community 2), 5 and 10 (community 3), 6 and 9 (community 5).

# All the top butterflies have a high degree (283 to 530) and between 77% and 91% of their neighbours belong to other species.

# Betweenness correlates with degree (Spearman 0.763) and with the fraction of neighbours from other species (0.786).
# So the butterflies with high betweenness are the ones connected to many individuals of other species, which makes them bridges between groups.
# The values are low (maximum 0.017) because the network is dense (diameter 4), so few shortest paths depend on a single node. The ranking matters more than the absolute values.

# Species 3 is the most bridging species: it has the highest mean betweenness (0.0020) and 11 of the top 5% nodes (41), even though it only has 61 butterflies.
# The most important bridge is butterfly 234 (species 3, betweenness 0.0173), followed by 638 (species 8) and 64 (species 1).

# Some top butterflies were placed by Louvain in the community of another species:
# 234 and 235 (labelled species 3) are in the community of species 2, 571 (species 7) is in the community of species 1, and 64 (species 1) is in the community of species 8.
# These are probably atypical individuals or butterflies that look like another species.

# The species that Louvain merges (3 and 7, 5 and 10, 6 and 9) are probably the visually most similar, and the bridge butterflies lie between them.
# This means these are the species that are hardest to tell apart visually.

# Limitations: betweenness is correlated with degree, so part of the result is that highly connected butterflies lie on more paths.
# The graph only contains the edges above the 75th percentile, so weak similarities are not represented.
# The weighted version was not stable (it depended on how similarity is converted into distance), so we used the unweighted version.
# The interpretation should be validated by looking at the images of the top butterflies (for example 234, 235, 571 and 64).

# Conclusion: betweenness centrality identified a small set of butterflies that connect species groups in the similarity network.
# These bridges are concentrated in species 3 and lie between the species that the communities merge, showing which species are hardest to distinguish visually.

