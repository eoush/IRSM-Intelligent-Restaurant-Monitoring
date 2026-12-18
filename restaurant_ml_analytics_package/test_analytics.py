import pandas as pd

from restaurant_ml_analytics.analytics.performance import generate_analytics

# Membaca dataset
df = pd.read_csv("restaurant_synthetic_dataset.csv")

# Menjalankan analisis
result = generate_analytics(
    df,
    delay_threshold=10,
    total_table_capacity=12
)

# Menampilkan KPI
print("\n=== RESTAURANT PERFORMANCE KPI ===")
for key, value in result["kpis"].items():
    print(f"{key}: {value}")

print("\n=== DAILY ANALYTICS ===")
print(result["daily"].head())

print("\n=== WEEKLY ANALYTICS ===")
print(result["weekly"].head())

print("\n=== MONTHLY ANALYTICS ===")
print(result["monthly"].head())

print("\n=== HOURLY ANALYTICS ===")
print(result["hourly"].head())