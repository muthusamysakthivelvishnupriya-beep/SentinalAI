import sys
import os

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT_DIR)

from config.settings import *

print("Project:", PROJECT_NAME)
print("Version:", VERSION)
print("Monitoring:", MONITORING_ENABLED)
print("Maximum failed attempts:", MAX_FAILED_ATTEMPTS)
print("Log file:", LOG_FILE)
