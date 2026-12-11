
from flow_control.stop_and_wait import stop_and_wait


# Simulation configuration
total_packets = 10
packet_size = 1000

transmission_delay = 0.1
ack_delay = 0.05


# Run simulation
result = stop_and_wait(
    total_packets,
    packet_size,
    transmission_delay,
    ack_delay
)


# Display results
print("=" * 50)
print("STOP-AND-WAIT PROTOCOL SIMULATOR")
print("=" * 50)

print("\nSIMULATION PARAMETERS")

print("Total Packets:", total_packets)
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
    "ACKs Received:",
    result["acknowledgements_received"]
)

print("Total Time:", result["total_time"], "seconds")

print("Throughput:", result["throughput"], "bps")

print(
    "Delivery Percentage:",
    result["delivery_percentage"], "%"
)

print("=" * 50)
