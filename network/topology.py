
import networkx as nx


def create_network():
    """
    Creates the initial network topology.
    """

    # Create an undirected graph
    G = nx.Graph()

    # Add routers
    routers = ["A", "B", "C", "D", "E"]
    G.add_nodes_from(routers)

    # Add connections with link costs
    connections = [
        ("A", "B", 2),
        ("B", "C", 3),
        ("C", "E", 2),
        ("E", "D", 4),
        ("D", "A", 5),
        ("B", "D", 1)
    ]

    G.add_weighted_edges_from(connections)

    return G


def add_router(G, router_name):
    """
    Adds a new router to the network.
    """

    if router_name in G.nodes:
        return False

    G.add_node(router_name)
    return True


def add_connection(G, router1, router2, cost):
    """
    Connects two routers with a specified link cost.
    """

    if router1 not in G.nodes or router2 not in G.nodes:
        return False

    if router1 == router2 or cost <= 0:
        return False

    G.add_edge(router1, router2, weight=cost)
    return True


def remove_connection(G, router1, router2):
    """
    Removes a connection between two routers.
    """

    if G.has_edge(router1, router2):
        G.remove_edge(router1, router2)
        return True

    return False
