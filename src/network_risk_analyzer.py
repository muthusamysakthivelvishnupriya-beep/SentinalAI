
import psutil


def analyze_network_risk():

    print("=" * 55)
    print("       SENTINELAI NETWORK RISK ANALYZER")
    print("=" * 55)

    connections = psutil.net_connections(kind="inet")

    total = 0
    listening = 0
    established = 0
    other = 0

    for connection in connections:

        total += 1

        if connection.status == "LISTEN":
            listening += 1

        elif connection.status == "ESTABLISHED":
            established += 1

        else:
            other += 1

    print("Total Connections:", total)
    print("Listening Connections:", listening)
    print("Established Connections:", established)
    print("Other Connections:", other)

    print("-" * 55)

    if established > 50:
        print("NOTICE: High number of established connections.")
    else:
        print("Connection count: Within configured threshold.")

    print("=" * 55)


if __name__ == "__main__":
    analyze_network_risk()
