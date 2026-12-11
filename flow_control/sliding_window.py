
def sliding_window(
    total_packets,
    window_size,
    packet_size,
    transmission_delay,
    ack_delay
):
    """
    Simulates a simplified Go-Back-N-style Sliding Window protocol.

    Assumptions:
    - No packet loss.
    - No ACK loss.
    - Cumulative acknowledgements.
    - Each window is transmitted before its ACK is received.
    """

    # Validate inputs
    if total_packets <= 0:
        raise ValueError("Total packets must be positive.")

    if window_size <= 0:
        raise ValueError("Window size must be positive.")

    if packet_size <= 0:
        raise ValueError("Packet size must be positive.")

    if transmission_delay < 0 or ack_delay < 0:
        raise ValueError("Delays cannot be negative.")

    events = []

    total_time = 0.0

    packets_sent = 0
    acknowledgements_received = 0

    # Begin transmission
    base = 1

    while base <= total_packets:

        # Calculate the current window
        window_end = min(
            base + window_size - 1,
            total_packets
        )

        # Send all packets in the current window
        for packet in range(base, window_end + 1):

            total_time += transmission_delay

            packets_sent += 1

            events.append({
                "packet": packet,
                "event": "Packet Sent",
                "time": round(total_time, 4)
            })

        # Receiver sends cumulative ACK
        total_time += ack_delay

        acknowledged_packets = window_end - base + 1

        acknowledgements_received += acknowledged_packets

        events.append({
            "packet": window_end,
            "event": "Cumulative ACK Received",
            "time": round(total_time, 4)
        })

        # Move the window forward
        base = window_end + 1

    # Calculate total transmitted data
    total_data_bits = packets_sent * packet_size * 8

    # Calculate throughput
    throughput = (
        total_data_bits / total_time
        if total_time > 0 else 0
    )

    # Calculate delivery percentage
    delivery_percentage = (
        acknowledgements_received / total_packets
    ) * 100

    return {
        "total_packets": total_packets,
        "packets_sent": packets_sent,
        "acknowledgements_received": acknowledgements_received,
        "total_time": round(total_time, 4),
        "throughput": round(throughput, 2),
        "delivery_percentage": round(delivery_percentage, 2),
        "events": events
    }
