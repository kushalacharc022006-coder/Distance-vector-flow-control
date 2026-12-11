
def stop_and_wait(
    total_packets,
    packet_size,
    transmission_delay,
    ack_delay
):
    """
    Simulates the Stop-and-Wait Flow Control protocol.

    Assumption:
    - No packet loss.
    - Every packet is successfully received.
    - Every ACK is successfully received.
    """

    # Validate inputs
    if total_packets <= 0:
        raise ValueError("Total packets must be positive.")

    if packet_size <= 0:
        raise ValueError("Packet size must be positive.")

    if transmission_delay < 0 or ack_delay < 0:
        raise ValueError("Delays cannot be negative.")

    events = []

    total_time = 0.0

    packets_sent = 0
    acknowledgements_received = 0

    # Send packets one at a time
    for packet in range(1, total_packets + 1):

        # Step 1: Transmit packet
        start_time = total_time

        total_time += transmission_delay

        packets_sent += 1

        events.append({
            "packet": packet,
            "event": "Packet Sent",
            "time": total_time
        })

        # Step 2: Receiver sends ACK
        total_time += ack_delay

        acknowledgements_received += 1

        events.append({
            "packet": packet,
            "event": "ACK Received",
            "time": total_time
        })

    # Calculate total transmitted data
    total_data_bits = packets_sent * packet_size * 8

    # Calculate throughput
    throughput = total_data_bits / total_time if total_time > 0 else 0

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
