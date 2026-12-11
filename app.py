
import streamlit as st

from network.topology import (
    create_network,
    add_router,
    add_connection,
    remove_connection
)

from network.visualization import visualize_network

# Page configuration
st.set_page_config(
    page_title="Network Simulator",
    page_icon="🌐",
    layout="wide"
)

# Application title
st.title("🌐 Distance Vector Routing and Flow Control Simulator")

st.markdown("""
An interactive simulation of computer networking concepts.

Explore network topology, distance vector routing,
flow control protocols, and performance analysis.
""")

# Sidebar navigation
st.sidebar.title("Navigation")

selected_page = st.sidebar.radio(
    "Choose a Module",
    [
        "Home",
        "Network Topology",
        "Distance Vector Routing",
        "Flow Control",
        "Performance Analysis"
    ]
)

st.divider()

# Page content
if selected_page == "Home":
    st.header("Welcome to Network Simulator")

    st.write("""
    This application demonstrates important computer networking concepts
    through interactive simulations and visualizations.
    """)

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Routing")
        st.info("Explore network topology and Distance Vector Routing.")

    with col2:
        st.subheader("Flow Control")
        st.info("Compare Stop-and-Wait and Sliding Window protocols.")


elif selected_page == "Network Topology":
    import streamlit as st
    import networkx as nx
    import pandas as pd

    from network.topology import (
        create_network,
        add_router,
        add_connection,
        remove_connection
    )

    from network.visualization import visualize_network

    st.header("Network Topology")
    st.write("Create and manage your computer network.")

    # Initialize network only once per session
    if "network" not in st.session_state:
        st.session_state.network = create_network()

    G = st.session_state.network

    # Display network statistics
    col1, col2 = st.columns(2)

    with col1:
        st.metric("Total Routers", G.number_of_nodes())

    with col2:
        st.metric("Total Connections", G.number_of_edges())

    st.subheader("Network Visualization")

    fig = visualize_network(G)
    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # Add Router
    st.subheader("Add Router")

    new_router = st.text_input("Router Name", key="new_router")

    if st.button("Add Router"):
        if new_router.strip():
            if new_router in G:
                st.warning("Router already exists.")
            else:
                add_router(G, new_router.strip())
                st.success(f"Router {new_router} added!")
                st.rerun()
        else:
            st.warning("Enter a router name.")

    st.divider()

    # Add Connection
    st.subheader("Add Connection")

    routers = list(G.nodes())

    col1, col2, col3 = st.columns(3)

    with col1:
        router1 = st.selectbox("Router 1", routers, key="router1")

    with col2:
        router2 = st.selectbox("Router 2", routers, key="router2")

    with col3:
        cost = st.number_input(
            "Connection Cost",
            min_value=1,
            value=1
        )

    if st.button("Add Connection"):
        if router1 == router2:
            st.warning("Choose two different routers.")
        elif G.has_edge(router1, router2):
            st.warning("Connection already exists.")
        else:
            add_connection(G, router1, router2, cost)
            st.success("Connection added successfully!")
            st.rerun()

    st.divider()

    # Remove Connection
    st.subheader("Remove Connection")

    edges = list(G.edges())

    if edges:
        selected_edge = st.selectbox(
            "Select Connection",
            edges,
            format_func=lambda edge: f"{edge[0]} - {edge[1]}"
        )

        if st.button("Remove Connection"):
            remove_connection(G, *selected_edge)
            st.success("Connection removed!")
            st.rerun()
    else:
        st.info("No connections available.")

    st.divider()

    # Connection Table
    st.subheader("Connection Details")

    connection_data = [
        {
            "Router 1": u,
            "Router 2": v,
            "Cost": data["weight"]
        }
        for u, v, data in G.edges(data=True)
    ]

    st.dataframe(
        pd.DataFrame(connection_data),
        use_container_width=True
    )



elif selected_page == "Distance Vector Routing":

    import pandas as pd

    from routing.distance_vector import distance_vector_routing
    from routing.routing_table import (
        get_all_routing_tables,
        get_routing_table,
        get_route
    )

    st.header("Distance Vector Routing")

    st.write("""
    Simulate the Distance Vector Routing algorithm and
    explore how routers calculate optimal paths.
    """)

    if "network" not in st.session_state:
        st.session_state.network = create_network()

    G = st.session_state.network

    if G.number_of_nodes() == 0:
        st.warning("Add routers before running routing.")
    else:
        if st.button("Run Distance Vector Algorithm"):
            with st.spinner("Calculating routing tables..."):
                tables, history, iterations, converged = (
                    distance_vector_routing(G)
                )

                st.session_state.routing_results = {
                    "tables": tables,
                    "history": history,
                    "iterations": iterations,
                    "converged": converged
                }

        if "routing_results" in st.session_state:
            results = st.session_state.routing_results

            st.divider()

            col1, col2 = st.columns(2)

            with col1:
                st.metric("Iterations", results["iterations"])

            with col2:
                st.metric(
                    "Convergence",
                    "Yes" if results["converged"] else "No"
                )

            if results["converged"]:
                st.success("All routing tables have converged.")
            else:
                st.warning("Algorithm did not converge.")

            st.subheader("Routing Tables")

            routers = list(results["tables"].keys())

            selected_router = st.selectbox(
                "Select Router",
                routers
            )

            routing_df = get_routing_table(
                results["tables"],
                selected_router
            )

            st.dataframe(
                routing_df,
                use_container_width=True,
                hide_index=True
            )

            st.divider()

            st.subheader("Find a Route")

            col1, col2 = st.columns(2)

            with col1:
                source = st.selectbox(
                    "Source Router",
                    routers,
                    key="route_source"
                )

            with col2:
                destination = st.selectbox(
                    "Destination Router",
                    routers,
                    key="route_destination"
                )

            if st.button("Find Route"):
                route = get_route(
                    results["tables"],
                    source,
                    destination
                )

                if route is None:
                    st.error("No route available.")
                else:
                    st.success(
                        " → ".join(route)
                    )

                    st.write(
                        f"Number of hops: {len(route) - 1}"
                    )

                    route_cost = results["tables"][source][destination]["cost"]

                    st.metric("Total Route Cost", route_cost)

            st.divider()

            st.subheader("All Routing Tables")

            all_tables = get_all_routing_tables(
                results["tables"]
            )

            for router, table in all_tables.items():
                with st.expander(f"Router {router}"):
                    st.dataframe(
                        table,
                        use_container_width=True,
                        hide_index=True
                    )


elif selected_page == "Flow Control":

    from flow_control.stop_and_wait import stop_and_wait
    from flow_control.sliding_window import sliding_window

    st.header("Flow Control Protocol Simulator")

    st.write(
        "Configure and simulate Stop-and-Wait and Sliding Window protocols."
    )

    protocol = st.selectbox(
        "Select Flow Control Protocol",
        ["Stop-and-Wait", "Sliding Window"]
    )

    st.subheader("Simulation Parameters")

    col1, col2 = st.columns(2)

    with col1:
        total_packets = st.number_input(
            "Total Packets",
            min_value=1,
            value=10
        )

        packet_size = st.number_input(
            "Packet Size (Bytes)",
            min_value=1,
            value=1000
        )

    with col2:
        transmission_delay = st.number_input(
            "Transmission Delay (seconds)",
            min_value=0.0,
            value=0.1,
            step=0.05
        )

        ack_delay = st.number_input(
            "ACK Delay (seconds)",
            min_value=0.0,
            value=0.05,
            step=0.05
        )

    if protocol == "Sliding Window":
        window_size = st.number_input(
            "Window Size",
            min_value=1,
            value=4
        )
    else:
        window_size = None

    if st.button("Run Simulation"):

        if protocol == "Stop-and-Wait":
            result = stop_and_wait(
                int(total_packets),
                int(packet_size),
                transmission_delay,
                ack_delay
            )

        else:
            result = sliding_window(
                int(total_packets),
                int(window_size),
                int(packet_size),
                transmission_delay,
                ack_delay
            )

        st.session_state.flow_result = result
        st.session_state.flow_protocol = protocol

    if "flow_result" in st.session_state:

        result = st.session_state.flow_result

        st.divider()
        st.subheader(
            f"{st.session_state.flow_protocol} Results"
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Packets Sent",
            result["packets_sent"]
        )

        col2.metric(
            "Total Time",
            f'{result["total_time"]} s'
        )

        col3.metric(
            "Throughput",
            f'{result["throughput"]} bps'
        )

        col1, col2 = st.columns(2)

        col1.metric(
            "ACKs Received",
            result["acknowledgements_received"]
        )

        col2.metric(
            "Delivery Percentage",
            f'{result["delivery_percentage"]}%'
        )

        st.divider()
        st.subheader("Transmission Event Log")

        import pandas as pd

        event_df = pd.DataFrame(result["events"])

        st.dataframe(
            event_df,
            use_container_width=True,
            hide_index=True
        )



elif selected_page == "Performance Analysis":

    from flow_control.stop_and_wait import stop_and_wait
    from flow_control.sliding_window import sliding_window

    from analysis.metrics import compare_protocols

    from analysis.charts import (
        plot_throughput_comparison,
        plot_time_comparison,
        plot_delivery_comparison
    )

    st.header("Performance Analysis")

    st.write("""
    Compare the performance of Stop-and-Wait and Sliding Window
    protocols using simulation results.
    """)

    st.subheader("Simulation Configuration")

    col1, col2 = st.columns(2)

    with col1:
        total_packets = st.number_input(
            "Total Packets",
            min_value=1,
            value=10,
            key="analysis_packets"
        )

        packet_size = st.number_input(
            "Packet Size (Bytes)",
            min_value=1,
            value=1000,
            key="analysis_packet_size"
        )

    with col2:
        transmission_delay = st.number_input(
            "Transmission Delay (seconds)",
            min_value=0.0,
            value=0.1,
            step=0.05,
            key="analysis_tx_delay"
        )

        ack_delay = st.number_input(
            "ACK Delay (seconds)",
            min_value=0.0,
            value=0.05,
            step=0.05,
            key="analysis_ack_delay"
        )

    window_size = st.number_input(
        "Sliding Window Size",
        min_value=1,
        value=4,
        key="analysis_window"
    )

    if st.button("Compare Protocols"):

        stop_result = stop_and_wait(
            int(total_packets),
            int(packet_size),
            transmission_delay,
            ack_delay
        )

        sliding_result = sliding_window(
            int(total_packets),
            int(window_size),
            int(packet_size),
            transmission_delay,
            ack_delay
        )

        comparison = compare_protocols(
            stop_result,
            sliding_result
        )

        st.session_state.performance_comparison = comparison

    if "performance_comparison" in st.session_state:

        comparison = st.session_state.performance_comparison

        st.divider()
        st.subheader("Performance Results")

        stop = comparison["stop_and_wait"]
        sliding = comparison["sliding_window"]

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("### Stop-and-Wait")

            st.metric("Throughput", f'{stop["throughput"]} bps')
            st.metric("Transmission Time", f'{stop["total_time"]} s')
            st.metric("Delivery", f'{stop["delivery_percentage"]}%')

        with col2:
            st.markdown("### Sliding Window")

            st.metric("Throughput", f'{sliding["throughput"]} bps')
            st.metric("Transmission Time", f'{sliding["total_time"]} s')
            st.metric("Delivery", f'{sliding["delivery_percentage"]}%')

        st.divider()
        st.subheader("Performance Improvement")

        col1, col2 = st.columns(2)

        col1.metric(
            "Throughput Improvement",
            f'{comparison["throughput_improvement"]}%'
        )

        col2.metric(
            "Time Reduction",
            f'{comparison["time_improvement"]}%'
        )

        st.write(
            f'Time Saved: {comparison["time_saved"]} seconds'
        )

        st.divider()
        st.subheader("Performance Visualization")

        st.markdown("### 1. Throughput Comparison")

        fig1 = plot_throughput_comparison(comparison)
        st.pyplot(fig1)
        import matplotlib.pyplot as plt
        plt.close(fig1)

        st.markdown("### 2. Transmission Time Comparison")

        fig2 = plot_time_comparison(comparison)
        st.pyplot(fig2)
        plt.close(fig2)

        st.markdown("### 3. Delivery Percentage Comparison")

        fig3 = plot_delivery_comparison(comparison)
        st.pyplot(fig3)
        plt.close(fig3)
