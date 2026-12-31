
import psutil


def analyze_processes():

    print("=" * 55)
    print("       SENTINELAI PROCESS ANALYZER")
    print("=" * 55)

    suspicious_count = 0

    for process in psutil.process_iter(
        ["pid", "name", "memory_percent"]
    ):
        try:
            info = process.info

            memory = info["memory_percent"] or 0
            name = info["name"] or "Unknown"

            if memory >= 20:
                print("\nHIGH MEMORY USAGE DETECTED")
                print("Process:", name)
                print("PID:", info["pid"])
                print("Memory:", round(memory, 2), "%")

                suspicious_count += 1

        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    print("\n" + "-" * 55)
    print("High-memory processes:", suspicious_count)

    if suspicious_count == 0:
        print("No high-memory processes detected.")

    print("=" * 55)


if __name__ == "__main__":
    analyze_processes()
