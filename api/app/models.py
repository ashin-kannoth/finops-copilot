from sqlalchemy import Column, Integer, String, Float
from .database import Base
  # Use the shared Base from db.py

class Billing(Base):
    __tablename__ = "billing"

    id = Column(Integer, primary_key=True, index=True)   # unique row ID
    invoice_month = Column(String, index=True)           # e.g. "2025-03"
    account_id = Column(String)
    subscription = Column(String)
    service = Column(String)
    resource_group = Column(String)
    resource_id = Column(String, index=True)
    region = Column(String)
    usage_qty = Column(Float)
    unit_cost = Column(Float)
    cost = Column(Float)


class Resource(Base):
    __tablename__ = "resources"

    id = Column(Integer, primary_key=True, index=True)
    resource_id = Column(String, unique=True, index=True)
    owner = Column(String, nullable=True)
    env = Column(String)
    tags_json = Column(String)   # store JSON as string
