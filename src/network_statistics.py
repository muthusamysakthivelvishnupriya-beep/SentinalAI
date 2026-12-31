
import psutil
import time


def collect_network_statistics():

    print("=" * 55)
    print("       SENTINELAI NETWORK STATISTICS")
    print("=" * 55)

    previous = psutil.net_io_counters()

    print("Collecting network data for 5 seconds...")
    time.sleep(5)

    current = psutil.net_io_counters()

    sent = current.bytes_sent - previous.bytes_sent
    received = current.bytes_recv - previous.bytes_recv

    print("-" * 55)
    print("Data Sent:", round(sent / 1024, 2), "KB")
    print("Data Received:", round(received / 1024, 2), "KB")

    print("-" * 55)
    print("Total Sent:", round(current.bytes_sent / (1024 ** 2), 2), "MB")
    print("Total Received:", round(current.bytes_recv / (1024 ** 2), 2), "MB")

    print("=" * 55)


if __name__ == "__main__":
    collect_network_statistics()
