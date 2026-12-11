
import pandas as pd
import math


def get_routing_table(tables, router):
    """
    Convert a router's routing information into a Pandas DataFrame.
    """

    if router not in tables:
        raise ValueError(f"Router {router} does not exist.")

    records = []

    for destination, info in tables[router].items():

        cost = info["cost"]

        if math.isinf(cost):
            cost = "INF"

        next_hop = info["next_hop"]

        if next_hop is None:
            next_hop = "-"

        records.append({
            "Destination": destination,
            "Cost": cost,
            "Next Hop": next_hop
        })

    return pd.DataFrame(records)


def get_all_routing_tables(tables):
    """
    Generate routing tables for every router.
    """

    all_tables = {}

    for router in tables:

        all_tables[router] = get_routing_table(
            tables, router
        )

    return all_tables


def get_route(tables, source, destination):
    """
    Find the complete route using next-hop information.
    """

    if source not in tables or destination not in tables:
        raise ValueError("Invalid source or destination router.")

    if math.isinf(tables[source][destination]["cost"]):
        return None

    if source == destination:
        return [source]

    path = [source]
    current = source

    # Prevent infinite loops if routing information is invalid.
    visited = {source}

    while current != destination:

        next_hop = tables[current][destination]["next_hop"]

        if next_hop is None or next_hop in visited:
            return None

        path.append(next_hop)
        visited.add(next_hop)

        current = next_hop

        if len(path) > len(tables):
            return None

    return path
