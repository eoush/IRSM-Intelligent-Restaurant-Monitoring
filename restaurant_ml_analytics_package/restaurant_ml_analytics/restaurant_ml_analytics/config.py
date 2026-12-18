from pathlib import Path

PACKAGE_DIR = Path(__file__).resolve().parent
MODEL_PATH = PACKAGE_DIR / "models" / "restaurant_wait_time_model.pkl"

FEATURE_COLUMNS = [
    "occupied_tables", "waiting_tables", "active_waiters",
    "total_customers", "customers_per_table", "hour", "day_type",
]
DELAY_THRESHOLD_MINUTES = 10.0
TOTAL_TABLE_CAPACITY = 12
