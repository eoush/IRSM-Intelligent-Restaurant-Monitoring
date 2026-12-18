import pandas as pd

from ..config import DELAY_THRESHOLD_MINUTES, TOTAL_TABLE_CAPACITY

REQUIRED_COLUMNS = [
    "date", "timestamp", "occupied_tables", "waiting_tables",
    "active_waiters", "total_customers", "customers_per_table",
    "actual_wait_time",
]


def generate_analytics(
    data,
    delay_threshold=DELAY_THRESHOLD_MINUTES,
    total_table_capacity=TOTAL_TABLE_CAPACITY,
):
    """Generate KPI and daily/weekly/monthly/hourly summaries.

    Each row must represent one customer-party/table waiting event.
    """
    df = data.copy()
    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    if df.empty:
        raise ValueError("Input dataset is empty.")
    if total_table_capacity <= 0:
        raise ValueError("total_table_capacity must be greater than zero.")

    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    if df["date"].isna().any():
        raise ValueError("Some date values could not be parsed.")

    numeric_cols = [
        "occupied_tables", "waiting_tables", "active_waiters",
        "total_customers", "customers_per_table", "actual_wait_time",
    ]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    if df[numeric_cols].isna().any().any():
        raise ValueError("Numeric columns contain missing or invalid values.")
    if (df["actual_wait_time"] < 0).any():
        raise ValueError("actual_wait_time cannot be negative.")

    delayed = df["actual_wait_time"] > delay_threshold
    if "hour" in df.columns:
        hours = pd.to_numeric(df["hour"], errors="coerce")
    else:
        hours = pd.to_datetime(
            df["timestamp"], format="%H:%M:%S", errors="coerce"
        ).dt.hour

    kpis = {
        "total_customer_events": int(len(df)),
        "total_customers_across_recorded_events": int(df["customers_per_table"].sum()),
        "average_waiting_time_minutes": round(float(df["actual_wait_time"].mean()), 2),
        "delayed_events": int(delayed.sum()),
        "delayed_service_rate_percent": round(float(delayed.mean() * 100), 2),
        "average_table_occupancy_at_recorded_events_percent": round(
            float(df["occupied_tables"].mean() / total_table_capacity * 100), 2
        ),
        "peak_arrival_hour": int(hours.value_counts().idxmax()) if hours.notna().any() else None,
        "delay_threshold_minutes": float(delay_threshold),
        "total_table_capacity_assumption": int(total_table_capacity),
    }

    daily_source = df.assign(delayed=delayed)
    daily = daily_source.groupby(df["date"].dt.date).agg(
        total_events=("actual_wait_time", "size"),
        average_waiting_time_minutes=("actual_wait_time", "mean"),
        delayed_events=("delayed", "sum"),
        average_occupied_tables=("occupied_tables", "mean"),
    ).reset_index(names="date")
    daily["delayed_service_rate_percent"] = (
        daily["delayed_events"] / daily["total_events"] * 100
    )
    daily["average_waiting_time_minutes"] = daily["average_waiting_time_minutes"].round(2)
    daily["delayed_service_rate_percent"] = daily["delayed_service_rate_percent"].round(2)

    weekly_source = df.assign(
        week=df["date"].dt.to_period("W").astype(str), delayed=delayed
    )
    weekly = weekly_source.groupby("week").agg(
        total_events=("actual_wait_time", "size"),
        average_waiting_time_minutes=("actual_wait_time", "mean"),
        delayed_events=("delayed", "sum"),
    ).reset_index()
    weekly["delayed_service_rate_percent"] = (
        weekly["delayed_events"] / weekly["total_events"] * 100
    )
    weekly["average_waiting_time_minutes"] = weekly["average_waiting_time_minutes"].round(2)
    weekly["delayed_service_rate_percent"] = weekly["delayed_service_rate_percent"].round(2)

    monthly_source = df.assign(
        month=df["date"].dt.to_period("M").astype(str), delayed=delayed
    )
    monthly = monthly_source.groupby("month").agg(
        total_events=("actual_wait_time", "size"),
        average_waiting_time_minutes=("actual_wait_time", "mean"),
        delayed_events=("delayed", "sum"),
    ).reset_index()
    monthly["delayed_service_rate_percent"] = (
        monthly["delayed_events"] / monthly["total_events"] * 100
    )
    monthly["average_waiting_time_minutes"] = monthly["average_waiting_time_minutes"].round(2)
    monthly["delayed_service_rate_percent"] = monthly["delayed_service_rate_percent"].round(2)

    hourly_source = df.assign(hour=hours).dropna(subset=["hour"])
    hourly = hourly_source.groupby("hour").agg(
        customer_arrival_events=("actual_wait_time", "size"),
        customers_across_recorded_events=("customers_per_table", "sum"),
        average_waiting_time_minutes=("actual_wait_time", "mean"),
    ).reset_index()
    if not hourly.empty:
        hourly["hour"] = hourly["hour"].astype(int)
        hourly["average_waiting_time_minutes"] = hourly["average_waiting_time_minutes"].round(2)

    return {
        "kpis": kpis,
        "daily": daily,
        "weekly": weekly,
        "monthly": monthly,
        "hourly": hourly,
    }
