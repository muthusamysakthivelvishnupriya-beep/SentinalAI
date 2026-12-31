
import json
from datetime import datetime
from pathlib import Path
from collections import Counter

PROJECT_ROOT = Path(__file__).resolve().parents[1]

SCORES_FILE = PROJECT_ROOT / "logs" / "final_ai_threat_scores.json"
HISTORY_FILE = PROJECT_ROOT / "logs" / "ai_analysis_history.json"
REPORT_FILE = (
    PROJECT_ROOT / "reports" /
    "advanced_ai_analysis_report.txt"
)


def load_json(file_path):

    if not file_path.exists():
        return []

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        return data if isinstance(data, list) else []

    except (json.JSONDecodeError, OSError):
        return []


def generate_report():

    print("\n======================================")
    print(" SENTINELAI - AI THREAT ANALYSIS REPORT")
    print("======================================")

    scores = load_json(SCORES_FILE)
    history = load_json(HISTORY_FILE)

    if not scores:
        print("No threat scoring records available!")
        return

    risk_distribution = Counter(
        item.get("final_risk_level", "UNKNOWN")
        for item in scores
        if isinstance(item, dict)
    )

    valid_records = [
        item for item in scores
        if isinstance(item, dict)
    ]

    highest_risk = max(
        valid_records,
        key=lambda item: float(item.get("final_threat_score", 0))
    )

    report_lines = [
        "=" * 65,
        "                 SENTINELAI",
        "          ADVANCED AI THREAT ANALYSIS REPORT",
        "=" * 65,
        "",
        "Generated At: " + datetime.now().astimezone().isoformat(),
        "",
        "1. ANALYSIS SUMMARY",
        "-" * 65,
        "Total IP Records Analyzed: " + str(len(valid_records)),
        "Total Historical Analysis Runs: " + str(len(history)),
        "",
        "2. RISK LEVEL DISTRIBUTION",
        "-" * 65
    ]

    for level in ["CRITICAL", "HIGH", "MEDIUM", "LOW"]:
        report_lines.append(
            level + ": " + str(risk_distribution.get(level, 0))
        )

    report_lines.extend([
        "",
        "3. HIGHEST RISK RECORD",
        "-" * 65,
        "IP Address: " + str(highest_risk.get("ip_address")),
        "Final Threat Score: " + str(
            highest_risk.get("final_threat_score")
        ),
        "Risk Level: " + str(
            highest_risk.get("final_risk_level")
        ),
        "",
        "4. INDIVIDUAL THREAT RECORDS",
        "-" * 65
    ])

    for item in valid_records:
        report_lines.extend([
            "",
            "IP Address: " + str(item.get("ip_address")),
            "AI Risk Score: " + str(item.get("ai_risk_score")),
            "Database Risk Score: " + str(
                item.get("database_risk_score")
            ),
            "Final Threat Score: " + str(
                item.get("final_threat_score")
            ),
            "Risk Level: " + str(item.get("final_risk_level"))
        ])

    report_lines.extend([
        "",
        "5. ANALYSIS HISTORY",
        "-" * 65
    ])

    for entry in history[-5:]:
        if isinstance(entry, dict):
            report_lines.append(
                "Analysis ID: " + str(entry.get("analysis_id"))
                + " | Timestamp: " + str(entry.get("timestamp"))
                + " | Records: " + str(entry.get("total_analyzed"))
            )

    report_lines.extend([
        "",
        "6. METHODOLOGY AND LIMITATIONS",
        "-" * 65,
        "The final score combines AI risk score (70%) and",
        "local threat database score (30%) when a database match exists.",
        "The scoring formula and thresholds are project-defined heuristics.",
        "The local database is not a verified external threat feed.",
        "AI model outputs are based on limited synthetic training data.",
        "Results should not be treated as confirmed cyberattacks.",
        "",
        "=" * 65,
        "                 END OF REPORT",
        "=" * 65
    ])

    REPORT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        file.write("\n".join(report_lines))

    print("\nREPORT GENERATED SUCCESSFULLY")
    print("Total analyzed:", len(valid_records))
    print("History runs:", len(history))
    print("Highest risk IP:", highest_risk.get("ip_address"))
    print("Report location:", REPORT_FILE)


if __name__ == "__main__":
    generate_report()
