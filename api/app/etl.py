import pandas as pd
from sqlalchemy.orm import Session
from api.app.database import engine, SessionLocal

from api.app.models import Billing, Resource
import os

def load_billing(csv_path: str):
    if not os.path.exists(csv_path):
        raise FileNotFoundError(f"Billing file not found: {csv_path}")

    df = pd.read_csv(csv_path)

    # Quality checks
    if df.isnull().any().any():
        print("⚠️ Billing data contains nulls.")
    if (df["cost"] < 0).any():
        print("⚠️ Billing data contains negative costs.")
    if df.duplicated(subset=["resource_id", "invoice_month"]).any():
        print("⚠️ Billing data contains duplicate resource_id entries.")

    # Insert into DB
    session: Session = SessionLocal()
    for _, row in df.iterrows():
        billing = Billing(**row.to_dict())
        session.add(billing)
    session.commit()
    session.close()
    print("✅ Billing data loaded.")

def load_resources(csv_path: str):
    if not os.path.exists(csv_path):
        raise FileNotFoundError(f"Resources file not found: {csv_path}")

    df = pd.read_csv(csv_path)

    # Quality checks
    if df.isnull().any().any():
        print("⚠️ Resource data contains nulls.")
    if df.duplicated(subset=["resource_id"]).any():
        print("⚠️ Duplicate resource_id in resources.")

    # Insert into DB
    session: Session = SessionLocal()
    for _, row in df.iterrows():
        resource = Resource(**row.to_dict())
        session.add(resource)
    session.commit()
    session.close()
    print("✅ Resource data loaded.")

def init_db():
    from api.app.models import Base
    Base.metadata.create_all(bind=engine)
    print("✅ Database initialized.")

# 👇 Run everything including verification
if __name__ == "__main__":
    init_db()
    load_billing("data/sample_billing.csv")
    load_resources("data/sample_resources.csv")

    # Verification
    session = SessionLocal()
    print("📊 Billing rows:", session.query(Billing).count())
    print("📊 Resource rows:", session.query(Resource).count())
    session.close()
