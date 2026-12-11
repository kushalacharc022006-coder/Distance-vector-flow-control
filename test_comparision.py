
from flow_control.stop_and_wait import stop_and_wait

from flow_control.sliding_window import sliding_window

from analysis.metrics import compare_protocols

from analysis.charts import (
    plot_throughput_comparison,
    plot_time_comparison,
    plot_delivery_comparison
)


# Simulation configuration
total_packets = 10
packet_size = 1000

transmission_delay = 0.1
ack_delay = 0.05

window_size = 4


# Run Stop-and-Wait
stop_result = stop_and_wait(
    total_packets,
    packet_size,
    transmission_delay,
    ack_delay
)


# Run Sliding Window
sliding_result = sliding_window(
    total_packets,
    window_size,
    packet_size,
    transmission_delay,
    ack_delay
)


# Compare results
comparison = compare_protocols(
    stop_result,
    sliding_result
)


# Display comparison
print("=" * 60)

print("FLOW CONTROL PERFORMANCE ANALYSIS")

print("=" * 60)


print("\nSTOP-AND-WAIT RESULTS")

for key, value in comparison["stop_and_wait"].items():

    print(f"{key}: {value}")


print("\nSLIDING WINDOW RESULTS")

for key, value in comparison["sliding_window"].items():

    print(f"{key}: {value}")


print("\nPERFORMANCE COMPARISON")

print(
    "Throughput Improvement:",
    comparison["throughput_improvement"],
    "%"
)

print(
    "Time Saved:",
    comparison["time_saved"],
    "seconds"
)

print(
    "Time Reduction:",
    comparison["time_improvement"],
    "%"
)


print("\nGenerating graphs...")


plot_throughput_comparison(comparison)

plot_time_comparison(comparison)

plot_delivery_comparison(comparison)


print("\nPerformance analysis completed!")

print("=" * 60)
