from pathlib import Path
import networkx as nx
from networkx.algorithms import community as nx_comm
import pandas as pd

# 1. Load both TSV files from inside their matching folders
DOWNLOADS_DIR = Path(r"C:\Users\Jordi\Downloads") #change directory to your path
labels_df = pd.read_csv(DOWNLOADS_DIR / "SS-Butterfly_labels.tsv" / "SS-Butterfly_labels.tsv", sep="\t",)
weights_df = pd.read_csv(DOWNLOADS_DIR / "SS-Butterfly_weights.tsv" / "SS-Butterfly_weights.tsv", sep="\t",)

# 2. Build the weighted graph
G = nx.Graph()

for node_id, species in zip(labels_df["# Node_ID"], labels_df["Species"]):
  G.add_node(int(node_id), species=int(species))

for n1, n2, w in zip(
    weights_df["# NodeID1"],
    weights_df["NodeID2"],
    weights_df["Image similarity weight"],
):
  G.add_edge(int(n1), int(n2), weight=float(w))

# 3. Run Louvain community detection using similarity weights
communities = nx_comm.louvain_communities(G, weight="weight", seed=42)
score = nx_comm.modularity(G, communities, weight="weight")

print(f"Found {len(communities)} communities (modularity: {score:.4f})\n")

# 4. Inspect each community and see which species are inside
node_to_comm = {
    node: i for i, comm in enumerate(communities, start=1) for node in comm
}
labels_df["Community"] = labels_df["# Node_ID"].map(node_to_comm)

for comm_id, group in labels_df.groupby("Community"):
  species_counts = group["Species"].value_counts().to_dict()
  print(f"Community {comm_id}: {len(group)} nodes | Species: {species_counts}")

'''
Output:
Found 7 communities (modularity: 0.4374)

Community 1: 70 nodes | Species: {1: 70}
Community 2: 88 nodes | Species: {2: 86, 3: 2}
Community 3: 187 nodes | Species: {7: 82, 3: 53, 10: 21, 9: 20, 2: 7, 5: 2, 1: 1, 6: 1}
Community 4: 91 nodes | Species: {8: 54, 1: 11, 4: 6, 5: 5, 6: 5, 7: 4, 9: 3, 10: 3}
Community 5: 85 nodes | Species: {4: 83, 5: 1, 7: 1}
Community 6: 165 nodes | Species: {6: 94, 9: 62, 3: 5, 10: 2, 7: 1, 8: 1}
Community 7: 146 nodes | Species: {5: 80, 10: 58, 9: 5, 3: 1, 4: 1, 7: 1}
---------------------------------------------------------------------------------

Community setection algorithm split the 832 butterflies into 7 communities witha modularity of 0.4374, showing same alignement with the image similarity clusters rather than 1-to-1 with the 10 species
Communities 1, 2 and 5 map a single dominant species: 1, 2, 4 respectively; showing almost no mixing as we can tell by the large value that these species have compared to the very small values of other species in the same community
Communities 3, 6 and 7 are large blended groups, most likely of visually similar species that share strong image similarity links
Community 4 is a more diffuse group, mainly species 8 with a lot of other smaller counts of different spefcies
'''

# PLOT 1: COMMUNITY SIZES BAR CHART

comm_sizes = labels_df["Community"].value_counts().sort_index()

plt.figure(figsize=(8, 5))
plt.bar(
    [f"C{c}" for c in comm_sizes.index], comm_sizes.values, edgecolor="black"
)
plt.xlabel("Detected Community")
plt.ylabel("Number of nodes")
plt.title(f"Community sizes (Louvain, modularity = {score:.4f})")
plt.tight_layout()
plt.savefig(DOWNLOADS_DIR / "louvain_community_sizes.png", dpi=300)
plt.show()

# PLOT 2: SPECIES VS COMMUNITY HEATMAP

ct = pd.crosstab(labels_df["Community"], labels_df["Species"]).sort_index()

plt.figure(figsize=(9, 5.5))
plt.imshow(ct.values, aspect="auto")
plt.colorbar(label="Number of nodes")
plt.xticks(range(len(ct.columns)), [f"Sp {s}" for s in ct.columns])
plt.yticks(range(len(ct.index)), [f"Community {c}" for c in ct.index])

for i in range(ct.shape[0]):
  for j in range(ct.shape[1]):
    val = ct.values[i, j]
    if val > 0:
      plt.text(
          j,
          i,
          str(val),
          ha="center",
          va="center",
          color="white" if val > ct.values.max() * 0.45 else "black",
          fontsize=8,
      )

plt.xlabel("Species")
plt.ylabel("Detected Community")
plt.title("Species composition across Louvain communities")
plt.tight_layout()
plt.savefig(DOWNLOADS_DIR / "louvain_species_heatmap.png", dpi=300)
plt.show()
