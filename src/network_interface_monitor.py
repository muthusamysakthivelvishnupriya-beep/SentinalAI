
import psutil
import socket


def monitor_interfaces():

    print("=" * 55)
    print("    SENTINELAI NETWORK INTERFACE MONITOR")
    print("=" * 55)

    interfaces = psutil.net_if_addrs()

    for interface, addresses in interfaces.items():

        print("\nInterface:", interface)

        for address in addresses:

            if address.family == socket.AF_INET:
                print("IPv4 Address:", address.address)

            elif address.family == socket.AF_INET6:
                print("IPv6 Address:", address.address)

    print("\nNetwork interface scan completed.")
    print("=" * 55)


if __name__ == "__main__":
    monitor_interfaces()
