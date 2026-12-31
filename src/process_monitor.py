
import psutil


def monitor_processes():

    print("=" * 55)
    print("       SENTINELAI PROCESS MONITOR")
    print("=" * 55)

    processes = []

    for process in psutil.process_iter(
        ["pid", "name", "cpu_percent", "memory_percent"]
    ):
        try:
            info = process.info

            processes.append(info)

        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    processes.sort(
        key=lambda item: item["memory_percent"] or 0,
        reverse=True
    )

    print("Total Processes:", len(processes))
    print("-" * 55)

    for process in processes[:10]:

        print("PID:", process["pid"])
        print("Name:", process["name"])
        print("Memory:", round(process["memory_percent"] or 0, 2), "%")
        print("-" * 30)

    print("Process monitoring completed.")
    print("=" * 55)


if __name__ == "__main__":
    monitor_processes()
