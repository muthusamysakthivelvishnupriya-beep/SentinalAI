# SENTINELAI – SYSTEM ARCHITECTURE

## 1. Architecture Overview

SentinelAI follows a modular Python-based architecture.
Each module performs a specific security analysis,
monitoring, reporting, or visualization function.

## 2. Main System Components

### A. Configuration Layer
Stores project settings, thresholds, and module
configuration details.

### B. Data Layer
Uses JSON, CSV, and other local files to store
security events, alerts, and reports.

### C. Detection and Analysis Layer
Processes security records and applies predefined
rules to identify suspicious activities.

### D. Threat Intelligence Layer
Performs local IP classification, reputation scoring,
and threat correlation using available records.

### E. Notification Layer
Creates security notification records and previews
for detected threats.

### F. Dashboard Layer
Uses Streamlit and visualization libraries to display
security statistics, trends, and alerts.

### G. Reporting Layer
Generates security summaries and exports information
into CSV and PDF formats.

## 3. System Workflow

1. Security records are collected from available files.
2. Data is processed by Python modules.
3. Detection rules identify suspicious patterns.
4. Threat scores and severity labels are generated.
5. Alerts and reports are created.
6. Dashboard modules display the available results.

## 4. Architecture Diagram

User / Security Records
        |
        v
Data Collection
        |
        v
Security Event Processing
        |
        v
Threat Detection and Analysis
        |
        v
Risk Classification
        |
        v
Alert and Report Generation
        |
        v
Dashboard Visualization

## 5. Architecture Note

The current implementation primarily processes local
JSON and CSV records and synthetic test scenarios.
It does not yet provide verified external threat
intelligence or continuous operating-system monitoring.