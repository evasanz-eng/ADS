#### DEGREE CENTRALITY ####

# 1. Degree centrality measures how many connections a node has relative to the maximum
#    number of connections it could have in the network.
#    In an undirected graph, this is calculated by dividing the node's degree by
#    the total number of nodes minus one.
#    The coefficient ranges between 0 and 1.

# 2. The objective of using this metric is to identify the most highly connected nodes
#    within the network and determine which nodes occupy more central positions.

# 3. In this scenario, this could help identify butterfly species that are more highly
#    connected to other species in the network, potentially reflecting greater similarity
#    in the relationships represented by the edges.

# 4.
# Calculate degree centrality for each node
degree_centrality = nx.degree_centrality(G)

# Calculate degree centrality statistics
print("Degree centrality statistics")
print("----------------------------------")
print(f"Average degree centrality: {sum(degree_centrality.values())/len(degree_centrality):.4f}")
print(f"Maximum degree centrality: {max(degree_centrality.values()):.4f}")
print(f"Minimum degree centrality: {min(degree_centrality.values()):.4f}")

# Sort nodes by degree centrality
sorted_degree_centrality = sorted(
    degree_centrality.items(),
    key=lambda x: x[1],
    reverse=True
)

print("\nTop 10 organisms by degree centrality")

for node, centrality in sorted_degree_centrality[:10]:
    label = G.nodes[node].get("label", node)
    print(f"{label}: {centrality:.4f}")

# 5. Analysis of results:
# The average degree centrality is 0.0424, meaning that on average, nodes are connected
# to approximately 4.24% of the other possible nodes in the network.
# The maximum degree centrality is 0.2928, indicating that the most highly connected
# organism is connected to approximately 29.28% of all other nodes.
# The minimum degree centrality is 0.0007, showing that some organisms have very few
# connections in comparison to the rest of the network.
# The top 10 organisms have the highest degree centrality values, meaning they are
# the most highly connected nodes in the network and may occupy more central positions.



