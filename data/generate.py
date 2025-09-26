import pandas as pd
import random
from faker import Faker
from datetime import datetime

fake = Faker()
months = pd.date_range("2025-04-01", "2025-09-01", freq="MS").strftime("%Y-%m").tolist()
services = ["Compute", "Storage", "Database", "Networking", "AI"]
regions = ["eastus", "westus", "centralindia", "southeastasia"]
envs = ["prod", "dev", "staging"]

billing_rows = []
resource_rows = []

for i in range(1000):  # 1000 billing entries
    resource_id = f"res-{i}"
    month = random.choice(months)
    service = random.choice(services)
    region = random.choice(regions)
    usage_qty = round(random.uniform(10, 500), 2)
    unit_cost = round(random.uniform(0.1, 2.0), 2)

    # 🔺 Inject anomaly: spike in May for AI
    if month == "2025-05" and service == "AI":
        unit_cost *= 5

    cost = round(usage_qty * unit_cost, 2)
    billing_rows.append([
        month, fake.uuid4(), "sub-A", service, f"rg-{random.randint(1,10)}",
        resource_id, region, usage_qty, unit_cost, cost
    ])

    # Resource metadata
    owner = fake.first_name() if random.random() > 0.1 else ""  # 10% missing owner
    env = random.choice(envs)
    tags = {"team": random.choice(["infra", "ml", "web"]), "critical": random.choice(["yes", "no"])}
    resource_rows.append([resource_id, owner, env, str(tags)])

# Save CSVs
pd.DataFrame(billing_rows, columns=[
    "invoice_month", "account_id", "subscription", "service", "resource_group",
    "resource_id", "region", "usage_qty", "unit_cost", "cost"
]).to_csv("data/sample_billing.csv", index=False)

pd.DataFrame(resource_rows, columns=["resource_id", "owner", "env", "tags_json"]).to_csv("data/sample_resources.csv", index=False)

print("✅ Synthetic data generated.")
