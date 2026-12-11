import networkx as nx

# Create a network
G = nx.Graph()

# Add connections with costs
G.add_weighted_edges_from([
    ("A", "B", 2),
    ("B", "C", 3),
    ("B", "D", 1),
    ("D", "C", 2),
    ("A", "D", 5)
])

# Display routers
print("Routers:", list(G.nodes()))

# Display connections
print("Connections:", list(G.edges(data=True)))