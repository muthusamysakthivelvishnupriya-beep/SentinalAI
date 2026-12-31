
import psutil
import json
from pathlib import Path
from datetime import datetime

LOG_FILE = Path("logs/network_events.json")


def log_network_events():

    connections = psutil.net_connections(kind="inet")
    events = []

    for connection in connections:

        local = connection.laddr
        remote = connection.raddr

        events.append({
            "timestamp": datetime.now().isoformat(),
            "pid": connection.pid,
            "local_address": (
                f"{local.ip}:{local.port}" if local else "N/A"
            ),
            "remote_address": (
                f"{remote.ip}:{remote.port}" if remote else "N/A"
            ),
            "status": connection.status
        })

    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)

    if LOG_FILE.exists():
        try:
            with open(LOG_FILE, "r", encoding="utf-8") as file:
                previous_events = json.load(file)

            if not isinstance(previous_events, list):
                previous_events = []

        except json.JSONDecodeError:
            previous_events = []
    else:
        previous_events = []

    previous_events.extend(events)

    with open(LOG_FILE, "w", encoding="utf-8") as file:
        json.dump(previous_events, file, indent=4)

    print("=" * 50)
    print("    SENTINELAI NETWORK EVENT LOGGER")
    print("=" * 50)
    print("New events recorded:", len(events))
    print("Total stored events:", len(previous_events))
    print("Log saved:", LOG_FILE)
    print("=" * 50)


if __name__ == "__main__":
    log_network_events()
