
import psutil


def analyze_system_health():

    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage("C:\\")

    warnings = []

    if cpu >= 80:
        warnings.append("High CPU usage")

    if memory.percent >= 80:
        warnings.append("High memory usage")

    if disk.percent >= 90:
        warnings.append("Low disk space")

    if len(warnings) >= 2:
        status = "CRITICAL"
    elif len(warnings) == 1:
        status = "WARNING"
    else:
        status = "HEALTHY"

    print("=" * 50)
    print("    SENTINELAI SYSTEM HEALTH ANALYZER")
    print("=" * 50)

    print("CPU Usage:", cpu, "%")
    print("RAM Usage:", memory.percent, "%")
    print("Disk Usage:", disk.percent, "%")

    print("-" * 50)
    print("Overall Health:", status)

    if warnings:
        print("\nDetected Issues:")
        for warning in warnings:
            print("-", warning)
    else:
        print("No resource warnings detected.")

    print("=" * 50)


if __name__ == "__main__":
    analyze_system_health()
