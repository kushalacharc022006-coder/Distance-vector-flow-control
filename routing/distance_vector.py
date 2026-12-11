
import math


def initialize_routing_tables(graph):
    """
    Initialize the routing table for every router.

    Each router initially knows:
    - Cost to itself = 0
    - Cost to direct neighbors = link cost
    - Cost to other routers = infinity
    """

    routers = list(graph.nodes())

    tables = {}

    for router in routers:

        tables[router] = {}

        for destination in routers:

            if router == destination:

                tables[router][destination] = {
                    "cost": 0,
                    "next_hop": None
                }

            elif graph.has_edge(router, destination):

                cost = graph[router][destination]["weight"]

                if cost <= 0:
                    raise ValueError("Link costs must be positive.")

                tables[router][destination] = {
                    "cost": cost,
                    "next_hop": destination
                }

            else:

                tables[router][destination] = {
                    "cost": math.inf,
                    "next_hop": None
                }

    return tables


def update_routing_tables(graph, old_tables):
    """
    Each router exchanges distance vectors with its neighbors
    and calculates the minimum-cost route to every destination.
    """

    new_tables = {}

    routers = list(graph.nodes())

    for router in routers:

        new_tables[router] = {}

        for destination in routers:

            # A router always has zero cost to itself.
            if router == destination:

                new_tables[router][destination] = {
                    "cost": 0,
                    "next_hop": None
                }

                continue

            best_cost = math.inf
            best_next_hop = None

            # Examine information from every direct neighbor.
            for neighbor in sorted(graph.neighbors(router)):

                link_cost = graph[router][neighbor]["weight"]

                if link_cost <= 0:
                    raise ValueError("Link costs must be positive.")

                neighbor_cost = old_tables[neighbor][destination]["cost"]

                # Bellman-Ford distance vector calculation.
                total_cost = link_cost + neighbor_cost

                if total_cost < best_cost:

                    best_cost = total_cost
                    best_next_hop = neighbor

            new_tables[router][destination] = {
                "cost": best_cost,
                "next_hop": best_next_hop
            }

    return new_tables


def tables_are_equal(old_tables, new_tables):
    """
    Check whether routing tables have stopped changing.
    """

    for router in old_tables:

        for destination in old_tables[router]:

            old_cost = old_tables[router][destination]["cost"]
            new_cost = new_tables[router][destination]["cost"]

            old_next_hop = old_tables[router][destination]["next_hop"]
            new_next_hop = new_tables[router][destination]["next_hop"]

            if old_cost != new_cost:
                return False

            if old_next_hop != new_next_hop:
                return False

    return True


def distance_vector_routing(graph, max_iterations=100):
    """
    Execute the Distance Vector Routing algorithm.

    Returns:
    - Final routing tables
    - Routing table history
    - Number of iterations
    - Convergence status
    """

    if max_iterations < 1:
        raise ValueError("Maximum iterations must be positive.")

    # Step 1: Initialize routing tables.
    tables = initialize_routing_tables(graph)

    # Store the initial routing tables.
    history = [tables]

    converged = False
    iterations = 0

    # Step 2: Exchange routing information.
    for iteration in range(max_iterations):

        new_tables = update_routing_tables(graph, tables)

        iterations += 1

        history.append(new_tables)

        # Step 3: Check convergence.
        if tables_are_equal(tables, new_tables):

            converged = True
            tables = new_tables
            break

        tables = new_tables

    return tables, history, iterations, converged
