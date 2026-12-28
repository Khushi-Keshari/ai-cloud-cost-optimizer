import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")

DATA_DIR =  BASE_DIR / "data"

DESCRIPTION_FILE = DATA_DIR / "project_description.txt"

PROFILE_FILE = DATA_DIR / "project_profile.json"

BILLING_FILE = DATA_DIR / "mock_billing.json"

REPORT_FILE = DATA_DIR / "cost_optimization_report.json"

LLM_API_KEY = os.getenv("LLM_API_KEY")
LLM_MODEL = os.getenv("LLM_MODEL", "openrouter/free")