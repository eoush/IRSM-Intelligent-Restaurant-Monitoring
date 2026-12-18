# Restaurant ML & Analytics Module

Portable Python module independent of Flask, FastAPI, Django, or Node.js.

## Model file required

Copy your trained `restaurant_wait_time_model.pkl` into:
`restaurant_ml_analytics/models/restaurant_wait_time_model.pkl`

The model artifact is not included in this starter package because it must be copied from your own Google Colab training run.

## Install

```bash
pip install -r requirements.txt
```

## Predict

```python
from restaurant_ml_analytics.ml.predict import load_model, predict_wait_time

model = load_model()  # Load once when the backend starts

result = predict_wait_time(
    occupied_tables=5,
    waiting_tables=2,
    active_waiters=3,
    total_customers=14,
    customers_per_table=4,
    hour=18,
    day_type="Weekend",
    model=model,
)
print(result)
```

## Analytics

```python
import pandas as pd
from restaurant_ml_analytics.analytics.performance import generate_analytics

events = pd.read_csv("restaurant_synthetic_dataset.csv")
result = generate_analytics(events)

print(result["kpis"])
result["daily"].to_csv("daily_analytics.csv", index=False)
result["weekly"].to_csv("weekly_analytics.csv", index=False)
result["monthly"].to_csv("monthly_analytics.csv", index=False)
result["hourly"].to_csv("hourly_analytics.csv", index=False)
```

## Data definitions and limitations

- One row represents one customer-party arrival/waiting event at one table.
- `actual_wait_time` is elapsed time from seated_at to first service interaction.
- `waiting_tables` should include the current table if it is still waiting.
- `active_waiters` must come from roster/status data, not merely visible waiter detections.
- `total_customers` is the restaurant-wide count at the event timestamp, not a cumulative sum.
- `customers_per_table` is the party size for that event.
- Occupancy KPI is event-weighted average occupied tables divided by configured capacity; it is not time-weighted occupancy.
- Delay threshold (10 minutes) and capacity (12 tables) are prototype assumptions.
- Synthetic-data results are for pipeline testing only, not real restaurant performance evidence.

## Integration

If the chosen backend runs Python, it can import these functions directly. If the backend uses Node.js or another non-Python stack, expose this Python module through an HTTP service (for example FastAPI) or another agreed integration boundary.

Load the model once at application startup, not on every prediction request. Only load trusted joblib/pickle model files.
