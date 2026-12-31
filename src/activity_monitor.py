
import psutil
from datetime import datetime


def monitor_system():

    print("=" * 50)
    print("       SENTINELAI ACTIVITY MONITOR")
    print("=" * 50)

    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage("C:\\")

    print("Timestamp:", datetime.now())
    print("-" * 50)

    print(f"CPU Usage: {cpu}%")
    print(f"Memory Usage: {memory.percent}%")
    print(f"Disk Usage: {disk.percent}%")

    print("-" * 50)

    if cpu >= 80:
        print("WARNING: High CPU usage detected!")
    else:
        print("CPU Status: NORMAL")

    if memory.percent >= 80:
        print("WARNING: High memory usage detected!")
    else:
        print("Memory Status: NORMAL")

    if disk.percent >= 90:
        print("WARNING: Low disk space detected!")
    else:
        print("Disk Status: NORMAL")

    print("=" * 50)


if __name__ == "__main__":
    monitor_system()
