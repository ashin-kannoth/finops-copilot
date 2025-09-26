# api/app/test_kpi.py

from api.app.kpi import monthly_cost_by_service, six_month_trend, top_n_cost_drivers

print("📊 Monthly Cost by Service (2025-04):")
print(monthly_cost_by_service("2025-04"))

print("\n📈 Six-Month Trend:")
for entry in six_month_trend():
    print(f"{entry['month']}: ₹{entry['total_cost']:.2f}")

print("\n🔥 Top 5 Cost Drivers (2025-04):")
for entry in top_n_cost_drivers("2025-04", n=5):
    print(f"{entry['resource_id']}: ₹{entry['cost']:.2f}")

