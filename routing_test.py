
from network.topology import create_network

from routing.distance_vector import distance_vector_routing


# Step 1: Create the network.
G = create_network()

print("=" * 55)
print("DISTANCE VECTOR ROUTING SIMULATOR")
print("=" * 55)

# Step 2: Execute Distance Vector Routing.
final_tables, history, iterations, converged = (
    distance_vector_routing(G)
)

# Step 3: Display initial routing table of Router A.
print("\nINITIAL ROUTING TABLE - ROUTER A")

for destination, info in history[0]["A"].items():

    cost = info["cost"]

    print(
        f"Destination: {destination}, "
        f"Cost: {cost}, "
        f"Next Hop: {info['next_hop']}"
    )


# Step 4: Display routing table after convergence.
print("\nFINAL ROUTING TABLES")

for router, table in final_tables.items():

    print(f"\nROUTER {router}")
    print("-" * 40)

    print(f"{'Destination':<15}{'Cost':<12}{'Next Hop'}")

    for destination, info in table.items():

        cost = info["cost"]

        if cost == float("inf"):
            cost = "INF"

        next_hop = info["next_hop"]

        if next_hop is None:
            next_hop = "-"

        print(
            f"{destination:<15}{str(cost):<12}{next_hop}"
        )


# Step 5: Display simulation status.
print("\n" + "=" * 55)

print("Total Iterations:", iterations)
print("Convergence Status:", converged)

print("=" * 55)
