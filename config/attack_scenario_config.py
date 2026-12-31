from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

ATTACK_SCENARIO_SETTINGS = {
    "output_file": PROJECT_ROOT / "data" / "attack_test_scenarios.json",
    "scenarios": [
        {
            "scenario_id": "ATK001",
            "name": "Repeated Failed Login",
            "severity": "HIGH",
            "event_type": "failed_login",
            "failed_attempts": 8,
            "ip_address": "192.0.2.10"
        },
        {
            "scenario_id": "ATK002",
            "name": "Critical Threat Simulation",
            "severity": "CRITICAL",
            "event_type": "suspicious_activity",
            "failed_attempts": 15,
            "ip_address": "192.0.2.20"
        },
        {
            "scenario_id": "ATK003",
            "name": "Medium Risk Activity",
            "severity": "MEDIUM",
            "event_type": "unusual_login",
            "failed_attempts": 3,
            "ip_address": "192.0.2.30"
        },
        {
            "scenario_id": "ATK004",
            "name": "Normal Login Activity",
            "severity": "LOW",
            "event_type": "successful_login",
            "failed_attempts": 0,
            "ip_address": "192.0.2.40"
        }
    ]
}

if __name__ == "__main__":
    print("SentinelAI Attack Scenario Configuration Loaded")
    print("Total scenarios:", len(ATTACK_SCENARIO_SETTINGS["scenarios"]))