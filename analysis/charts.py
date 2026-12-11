
import matplotlib.pyplot as plt


def plot_throughput_comparison(comparison):
    stop = comparison["stop_and_wait"]["throughput"]
    sliding = comparison["sliding_window"]["throughput"]

    fig, ax = plt.subplots(figsize=(8, 5))

    ax.bar(
        ["Stop-and-Wait", "Sliding Window"],
        [stop, sliding]
    )

    ax.set_title("Throughput Comparison")
    ax.set_ylabel("Throughput (bps)")
    ax.set_xlabel("Protocol")

    fig.tight_layout()
    return fig


def plot_time_comparison(comparison):
    stop = comparison["stop_and_wait"]["total_time"]
    sliding = comparison["sliding_window"]["total_time"]

    fig, ax = plt.subplots(figsize=(8, 5))

    ax.bar(
        ["Stop-and-Wait", "Sliding Window"],
        [stop, sliding]
    )

    ax.set_title("Transmission Time Comparison")
    ax.set_ylabel("Time (seconds)")
    ax.set_xlabel("Protocol")

    fig.tight_layout()
    return fig


def plot_delivery_comparison(comparison):
    stop = comparison["stop_and_wait"]["delivery_percentage"]
    sliding = comparison["sliding_window"]["delivery_percentage"]

    fig, ax = plt.subplots(figsize=(8, 5))

    ax.bar(
        ["Stop-and-Wait", "Sliding Window"],
        [stop, sliding]
    )

    ax.set_title("Delivery Percentage Comparison")
    ax.set_ylabel("Delivery (%)")
    ax.set_xlabel("Protocol")
    ax.set_ylim(0, 110)

    fig.tight_layout()
    return fig
