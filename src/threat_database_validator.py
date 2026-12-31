
import json
import ipaddress
from pathlib import Path

DATABASE_FILE = Path("data/ip_threat_database.json")

VALID_LEVELS = {"CRITICAL", "HIGH", "MEDIUM", "LOW"}


def validate_database():

    print("\n====================================")
    print(" SENTINELAI - DATABASE VALIDATOR")
    print("====================================")

    if not DATABASE_FILE.exists():
        print("Database not found!")
        return

    try:
        with open(DATABASE_FILE, "r", encoding="utf-8") as file:
            database = json.load(file)

    except (json.JSONDecodeError, OSError) as error:
        print("Database error:", error)
        return

    if not isinstance(database, list):
        print("Invalid database structure!")
        return

    valid_count = 0
    invalid_count = 0

    for index, record in enumerate(database, start=1):

        errors = []

        if not isinstance(record, dict):
            errors.append("Record is not a dictionary")
        else:
            ip_address = record.get("ip_address")
            threat_level = record.get("threat_level")

            try:
                ipaddress.ip_address(ip_address)
            except (ValueError, TypeError):
                errors.append("Invalid IP address")

            if threat_level not in VALID_LEVELS:
                errors.append("Invalid threat level")

        if errors:
            invalid_count += 1
            print(f"\nRecord {index}: INVALID")

            for error in errors:
                print("-", error)

        else:
            valid_count += 1

    print("\n====================================")
    print("VALID RECORDS:", valid_count)
    print("INVALID RECORDS:", invalid_count)
    print("VALIDATION COMPLETED")
    print("====================================")


if __name__ == "__main__":
    validate_database()
