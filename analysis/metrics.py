
def calculate_metrics(result):
    """
    Extract and calculate performance metrics
    from a flow control simulation.
    """

    total_packets = result["total_packets"]
    packets_sent = result["packets_sent"]
    acknowledgements = result["acknowledgements_received"]

    total_time = result["total_time"]

    throughput = result["throughput"]

    delivery_percentage = (
        acknowledgements / total_packets
    ) * 100 if total_packets > 0 else 0

    return {
        "total_packets": total_packets,
        "packets_sent": packets_sent,
        "acknowledgements": acknowledgements,
        "total_time": total_time,
        "throughput": round(throughput, 2),
        "delivery_percentage": round(delivery_percentage, 2)
    }


def compare_protocols(stop_wait, sliding):
    """
    Compare Stop-and-Wait and Sliding Window results.
    """

    stop_metrics = calculate_metrics(stop_wait)
    sliding_metrics = calculate_metrics(sliding)

    stop_throughput = stop_metrics["throughput"]
    sliding_throughput = sliding_metrics["throughput"]

    stop_time = stop_metrics["total_time"]
    sliding_time = sliding_metrics["total_time"]

    throughput_improvement = 0

    if stop_throughput > 0:

        throughput_improvement = (
            (sliding_throughput - stop_throughput)
            / stop_throughput
        ) * 100

    time_saved = stop_time - sliding_time

    time_improvement = (
        (time_saved / stop_time) * 100
        if stop_time > 0 else 0
    )

    return {
        "stop_and_wait": stop_metrics,
        "sliding_window": sliding_metrics,
        "throughput_improvement": round(
            throughput_improvement, 2
        ),
        "time_saved": round(time_saved, 4),
        "time_improvement": round(time_improvement, 2)
    }
