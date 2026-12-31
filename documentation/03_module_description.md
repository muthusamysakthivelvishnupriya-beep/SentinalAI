# SENTINELAI – MODULE DESCRIPTION

## 1. Project Configuration
Stores configuration settings, thresholds, and
parameters required by different modules.

## 2. Security Log Analysis
Reads available security event records and processes
them for further analysis.

## 3. Threat Detection
Uses predefined rules to identify suspicious
activities and repeated login failures.

## 4. IP Risk Analysis
Analyzes IP-related records and assigns risk
classifications using local scoring rules.

## 5. Threat Intelligence Correlation
Combines available IP risk information and
security event records to identify patterns.

## 6. Automated Notification
Generates notification records and previews
for high-risk and critical security events.

## 7. Attack Scenario Testing
Creates synthetic security scenarios to test
the project's detection and analysis modules.

## 8. Dashboard and Visualization
Uses Streamlit, Pandas, and Matplotlib to present
security statistics, alerts, and trends.

## 9. Report Generation
Creates security reports and supports CSV and
PDF report generation.

## 10. System Diagnostics
Checks Python syntax, JSON integrity, file
availability, duplicate records, and file sizes.

## 11. Integration and Validation
Runs structural checks and integration tests
across selected project modules.

## 12. Project Limitations

- Detection is mainly rule-based.
- Test attacks are synthetic.
- IP reputation is based on local records.
- Geographic IP verification is not connected
  to a real geolocation database.
- Email notifications are previews, not actual
  email delivery.
- The project is not a production SIEM platform.