import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from config.dashboard_redesign_config import DASHBOARD_SETTINGS


def get_dashboard_theme():
    theme = DASHBOARD_SETTINGS.get("theme", "dark")

    themes = {
        "dark": {
            "background": "#0E1117",
            "secondary_background": "#161B22",
            "text": "#FFFFFF",
            "primary_color": "#00C2FF"
        },
        "light": {
            "background": "#FFFFFF",
            "secondary_background": "#F0F2F6",
            "text": "#111111",
            "primary_color": "#0068C9"
        }
    }

    return themes.get(theme, themes["dark"])


if __name__ == "__main__":
    print("===== SENTINELAI DASHBOARD THEME =====")

    selected_theme = DASHBOARD_SETTINGS.get("theme", "dark")
    theme_settings = get_dashboard_theme()

    print(f"Selected Theme: {selected_theme}")

    for setting, value in theme_settings.items():
        print(f"{setting}: {value}")

    print("Dashboard theme manager loaded successfully.")