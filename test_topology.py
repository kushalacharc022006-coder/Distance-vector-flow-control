
from network.topology import (
    create_network,
    add_router,
    add_connection,
    remove_connection
)

from network.visualization import visualize_network


# Create initial network
G = create_network()

print("Initial Routers:", list(G.nodes()))

print("\nInitial Connections:")

for u, v, data in G.edges(data=True):
    print(f"{u} <--> {v} : Cost = {data['weight']}")


# Test adding a router
print("\nAdding Router F:")

print(add_router(G, "F"))


# Test adding a connection
print("\nConnecting E and F:")

print(add_connection(G, "E", "F", 3))


# Test removing a connection
print("\nRemoving connection A-B:")

print(remove_connection(G, "A", "B"))


# Display updated network
print("\nUpdated Routers:", list(G.nodes()))
print("Updated Connections:", list(G.edges()))


# Generate visualization
fig = visualize_network(G)

fig.show()
