
from flow_control.sliding_window import sliding_window


# Simulation configuration
total_packets = 10
window_size = 4

packet_size = 1000
transmission_delay = 0.1
ack_delay = 0.05


# Run simulation
result = sliding_window(
    total_packets,
    window_size,
    packet_size,
    transmission_delay,
    ack_delay
)


print("=" * 55)
print("SLIDING WINDOW PROTOCOL SIMULATOR")
print("=" * 55)


print("\nSIMULATION PARAMETERS")

print("Total Packets:", total_packets)
print("Window Size:", window_size)
print("Packet Size:", packet_size, "bytes")

print("Transmission Delay:", transmission_delay, "seconds")
print("ACK Delay:", ack_delay, "seconds")


print("\nTRANSMISSION EVENTS")

for event in result["events"]:

    print(
        f"Packet {event['packet']} | "
        f"{event['event']} | "
        f"Time: {event['time']:.2f}s"
    )


print("\nSIMULATION RESULTS")

print("Packets Sent:", result["packets_sent"])

print(
    "Acknowledgements Received:",
    result["acknowledgements_received"]
)

print("Total Time:", result["total_time"], "seconds")

print("Throughput:", result["throughput"], "bps")

print(
    "Delivery Percentage:",
    result["delivery_percentage"],
    "%"
)

print("=" * 55)
