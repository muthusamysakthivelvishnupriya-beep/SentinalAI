
import psutil


def monitor_network():

    print("=" * 55)
    print("       SENTINELAI NETWORK MONITOR")
    print("=" * 55)

    connections = psutil.net_connections(kind="inet")

    print("Total Connections:", len(connections))
    print("-" * 55)

    for connection in connections[:20]:

        local = connection.laddr
        remote = connection.raddr

        local_address = (
            f"{local.ip}:{local.port}" if local else "N/A"
        )

        remote_address = (
            f"{remote.ip}:{remote.port}" if remote else "N/A"
        )

        print("PID:", connection.pid)
        print("Local:", local_address)
        print("Remote:", remote_address)
        print("Status:", connection.status)
        print("-" * 30)

    print("Network monitoring completed.")
    print("=" * 55)


if __name__ == "__main__":
    monitor_network()
