import json
from pathlib import Path

DATABASE_FILE = Path("data/ip_threat_database.json")


def lookup_ip():

    print("\n================================")
    print(" SENTINELAI - IP LOOKUP")
    print("================================")

    if not DATABASE_FILE.exists():
        print("IP threat database not found!")
        return

    try:
        with open(DATABASE_FILE, "r", encoding="utf-8") as file:
            database = json.load(file)

    except (json.JSONDecodeError, OSError) as error:
        print("Unable to read database:", error)
        return

    search_ip = input("\nEnter IP address to search: ").strip()

    for record in database:

        if record.get("ip_address") == search_ip:

            print("\nIP ADDRESS FOUND")
            print("----------------------------")
            print("IP Address:", record.get("ip_address"))
            print("Threat Level:", record.get("threat_level", "Unknown"))
            print("Classification:", record.get("classification", "Unknown"))
            print("Last Updated:", record.get("last_updated", "Unknown"))
            return

    print("\nIP address not found in database.")


if __name__ == "__main__":
    lookup_ip()