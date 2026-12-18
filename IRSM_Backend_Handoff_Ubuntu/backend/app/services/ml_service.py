import os
import sys
from pathlib import Path
from functools import lru_cache

from dotenv import load_dotenv

load_dotenv()

ml_package_root = os.getenv("ML_PACKAGE_ROOT")

if not ml_package_root:
    raise RuntimeError("ML_PACKAGE_ROOT belum dikonfigurasi.")

ml_package_root = Path(ml_package_root).expanduser().resolve()

if not (ml_package_root / "restaurant_ml_analytics").is_dir():
    raise RuntimeError(f"ML package tidak ditemukan: {ml_package_root}")

if str(ml_package_root) not in sys.path:
    sys.path.insert(0, str(ml_package_root))

from restaurant_ml_analytics.ml.predict import (
    load_model,
    predict_wait_time as ml_predict_wait_time,
)

@lru_cache(maxsize=1)
def get_ml_model():
    return load_model()

def predict_wait_time(
    occupied_tables,
    waiting_tables,
    active_waiters,
    total_customers,
    customers_per_table,
    hour,
    day_type,
):
    values = {
        "occupied_tables": occupied_tables,
        "waiting_tables": waiting_tables,
        "active_waiters": active_waiters,
        "total_customers": total_customers,
        "customers_per_table": customers_per_table,
    }

    for name, value in values.items():
        if isinstance(value, bool) or not isinstance(value, int) or value < 0:
            raise ValueError(f"{name} harus integer non-negatif.")

    if isinstance(hour, bool) or not isinstance(hour, int) or not 0 <= hour <= 23:
        raise ValueError("hour harus antara 0 dan 23.")

    if day_type not in ("Weekday", "Weekend"):
        raise ValueError("day_type harus Weekday atau Weekend.")

    return ml_predict_wait_time(
        occupied_tables=occupied_tables,
        waiting_tables=waiting_tables,
        active_waiters=active_waiters,
        total_customers=total_customers,
        customers_per_table=customers_per_table,
        hour=hour,
        day_type=day_type,
        model=get_ml_model(),
    )
