import json
import sys
from pathlib import Path
from datetime import datetime

PROJECT_ROOT = Path(__file__).resolve().parents[1]

sys.path.insert(0, str(PROJECT_ROOT))

from config.attack_scenario_config import ATTACK_SCENARIO_SETTINGS


def generate_scenarios():
    scenarios = []

    for item in ATTACK_SCENARIO_SETTINGS["scenarios"]:
        scenario = item.copy()
        scenario["generated_at"] = datetime.now().isoformat()
        scenario["test_status"] = "SIMULATED"
        scenarios.append(scenario)

    return scenarios


def main():
    output_file = ATTACK_SCENARIO_SETTINGS["output_file"]
    output_file.parent.mkdir(parents=True, exist_ok=True)

    scenarios = generate_scenarios()

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(scenarios, file, indent=4)

    print("=" * 50)
    print("SENTINELAI ATTACK SCENARIO GENERATOR")
    print("=" * 50)
    print("Scenarios generated:", len(scenarios))

    for scenario in scenarios:
        print(
            scenario["scenario_id"],
            "-",
            scenario["name"],
            "-",
            scenario["severity"]
        )

    print("\nSaved to:", output_file)
    print("=" * 50)


if __name__ == "__main__":
    main()