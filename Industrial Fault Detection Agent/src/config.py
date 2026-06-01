import os
from dotenv import load_dotenv

load_dotenv()

# API Keys
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Industrial Engineering Thresholds
TEMP_THRESHOLD = 180.0       # Safe ceiling in °C
VIBRATION_THRESHOLD = 4.5    # Safe ceiling in mm/s

# Data Paths
RAW_DATA_PATH = "data/raw/telemetry_snapshot.csv"
MANUALS_DIR = "data/manuals/"