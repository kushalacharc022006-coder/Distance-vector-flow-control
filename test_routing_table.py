
from network.topology import create_network

from routing.distance_vector import distance_vector_routing

from routing.routing_table import (
    get_routing_table,
    get_all_routing_tables,
    get_route
)


# Create network
G = create_network()

# Run routing algorithm
tables, history, iterations, converged = (
    distance_vector_routing(G)
)

print("=" * 50)
print("ROUTING TABLE MANAGEMENT TEST")
print("=" * 50)

# Test 1: Display Router A routing table
print("\nROUTER A ROUTING TABLE")

table_a = get_routing_table(tables, "A")

print(table_a.to_string(index=False))


# Test 2: Display all routing tables
print("\nALL ROUTING TABLES")

all_tables = get_all_routing_tables(tables)

for router, table in all_tables.items():

    print(f"\nROUTER {router}")
    print(table.to_string(index=False))


# Test 3: Find route from A to E
print("\nROUTE CALCULATION")

source = "A"
destination = "E"

path = get_route(tables, source, destination)

if path:

    total_cost = tables[source][destination]["cost"]

    print("Source:", source)
    print("Destination:", destination)
    print("Path:", " -> ".join(path))
    print("Total Cost:", total_cost)

else:

    print("Destination is unreachable.")


# Test 4: Check convergence
print("\nCONVERGENCE STATUS:", converged)
print("Iterations:", iterations)

print("=" * 50)
