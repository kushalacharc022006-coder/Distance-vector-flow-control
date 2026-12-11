
import networkx as nx
import plotly.graph_objects as go


def visualize_network(G):

    # Generate node positions
    pos = nx.spring_layout(G, seed=42)

    # Store edge coordinates
    edge_x = []
    edge_y = []

    for u, v in G.edges():

        x0, y0 = pos[u]
        x1, y1 = pos[v]

        edge_x.extend([x0, x1, None])
        edge_y.extend([y0, y1, None])

    # Draw network connections
    edge_trace = go.Scatter(
        x=edge_x,
        y=edge_y,
        mode="lines",
        line=dict(width=2, color="gray"),
        hoverinfo="none"
    )

    # Draw routers
    node_x = [pos[node][0] for node in G.nodes()]
    node_y = [pos[node][1] for node in G.nodes()]

    node_trace = go.Scatter(
        x=node_x,
        y=node_y,
        mode="markers+text",
        text=list(G.nodes()),
        textposition="top center",
        marker=dict(
            size=35,
            color="royalblue",
            line=dict(width=2, color="white")
        )
    )

    # Display link costs
    edge_labels = []

    for u, v, data in G.edges(data=True):

        x0, y0 = pos[u]
        x1, y1 = pos[v]

        edge_labels.append(
            go.Scatter(
                x=[(x0 + x1) / 2],
                y=[(y0 + y1) / 2],
                mode="text",
                text=[str(data["weight"])],
                textfont=dict(size=14, color="orange"),
                hoverinfo="none"
            )
        )

    # Combine everything
    fig = go.Figure(
        data=[edge_trace, node_trace] + edge_labels
    )

    fig.update_layout(
        title="Computer Network Topology",
        showlegend=False,
        xaxis=dict(visible=False),
        yaxis=dict(visible=False),
        height=500,
        margin=dict(l=20, r=20, t=50, b=20)
    )

    return fig
