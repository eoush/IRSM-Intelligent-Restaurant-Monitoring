import joblib
import pandas as pd

from ..config import FEATURE_COLUMNS, MODEL_PATH, DELAY_THRESHOLD_MINUTES


def load_model(model_path=MODEL_PATH):
    """Load the trained model pipeline once at application startup."""
    if not model_path.exists():
        raise FileNotFoundError(
            f"Model file not found: {model_path}. Copy "
            "restaurant_wait_time_model.pkl into the models/ folder."
        )
    return joblib.load(model_path)


def predict_wait_time(
    occupied_tables, waiting_tables, active_waiters,
    total_customers, customers_per_table, hour, day_type, model=None
):
    """Predict waiting time in minutes for one newly seated party."""
    values = {
        "occupied_tables": occupied_tables,
        "waiting_tables": waiting_tables,
        "active_waiters": active_waiters,
        "total_customers": total_customers,
        "customers_per_table": customers_per_table,
        "hour": hour,
        "day_type": day_type,
    }

    if day_type not in ("Weekday", "Weekend"):
        raise ValueError("day_type must be 'Weekday' or 'Weekend'.")
    if not 0 <= int(hour) <= 23:
        raise ValueError("hour must be between 0 and 23.")
    for key in FEATURE_COLUMNS[:-2]:
        if float(values[key]) < 0:
            raise ValueError(f"{key} cannot be negative.")

    input_df = pd.DataFrame([values], columns=FEATURE_COLUMNS)
    active_model = model if model is not None else load_model()
    predicted = max(0.0, float(active_model.predict(input_df)[0]))

    if predicted <= 5:
        risk = "Low"
    elif predicted <= DELAY_THRESHOLD_MINUTES:
        risk = "Medium"
    else:
        risk = "High"

    return {
        "predicted_wait_time_minutes": round(predicted, 2),
        "risk_level": risk,
        "delay_threshold_minutes": DELAY_THRESHOLD_MINUTES,
        "is_high_delay_risk": predicted > DELAY_THRESHOLD_MINUTES,
    }
