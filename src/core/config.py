
from pathlib import Path

# Project root
BASE_DIR = Path(__file__).resolve().parents[2]

# Data
DATA_DIR = BASE_DIR / "data"
DATABASE_PATH = DATA_DIR / "accounting.db"
NCT_JSON_PATH = DATA_DIR / "plan_comptable_nct.json"

# Embedding model
MODEL_NAME = (
    "sentence-transformers/"
    "paraphrase-multilingual-mpnet-base-v2"
)

# Recommendation
TOP_K = 3

# Create data directory if necessary
DATA_DIR.mkdir(parents=True, exist_ok=True)
