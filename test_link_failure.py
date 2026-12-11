
from network.topology import create_network, remove_connection

from routing.distance_vector import distance_vector_routing

from routing.routing_table import get_route


# Create initial network
G = create_network()

# Calculate initial routes
tables, _, _, _ = distance_vector_routing(G)

print("BEFORE LINK FAILURE")

print("Route A to E:", get_route(tables, "A", "E"))
print("Cost:", tables["A"]["E"]["cost"])


# Simulate link failure
print("\nRemoving connection B-C")

remove_connection(G, "B", "C")


# Recalculate routing tables
new_tables, _, iterations, converged = (
    distance_vector_routing(G)
)

print("\nAFTER LINK FAILURE")

print("Route A to E:", get_route(new_tables, "A", "E"))
print("Cost:", new_tables["A"]["E"]["cost"])

print("\nConverged:", converged)
print("Iterations:", iterations)
