
import platform
import psutil
from datetime import datetime


def collect_system_info():

    print("=" * 45)
    print("       SENTINELAI SYSTEM MONITOR")
    print("=" * 45)

    print("Operating System:", platform.system())
    print("OS Version:", platform.version())
    print("Computer Name:", platform.node())
    print("Processor:", platform.processor())

    print("-" * 45)

    cpu_usage = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage("/")

    print("CPU Usage:", str(cpu_usage) + "%")
    print("RAM Usage:", str(memory.percent) + "%")
    print("Disk Usage:", str(disk.percent) + "%")

    print("-" * 45)
    print("Checked At:", datetime.now())
    print("=" * 45)


if __name__ == "__main__":
    collect_system_info()
