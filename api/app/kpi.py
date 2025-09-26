from sqlalchemy import func
from api.app.database import SessionLocal


from .models import Billing

def monthly_cost_by_service(month: str):
    """Return total cost by service for a given month"""
    session = SessionLocal()
    rows = (
        session.query(Billing.service, func.sum(Billing.cost).label("total"))
        .filter(Billing.invoice_month == month)
        .group_by(Billing.service)
        .all()
    )
    session.close()
    return {service: float(total) for service, total in rows}

def six_month_trend():
    """Return last 6 months of total spend"""
    session = SessionLocal()
    rows = (
        session.query(Billing.invoice_month, func.sum(Billing.cost).label("total"))
        .group_by(Billing.invoice_month)
        .order_by(Billing.invoice_month)
        .all()
    )
    session.close()
    return [{"month": m, "total_cost": float(t)} for m, t in rows]


def top_n_cost_drivers(month: str, n=5):
    """Return top N resources contributing to cost in a given month"""
    session = SessionLocal()
    rows = (
        session.query(Billing.resource_id, func.sum(Billing.cost).label("total"))
        .filter(Billing.invoice_month == month)
        .group_by(Billing.resource_id)
        .order_by(func.sum(Billing.cost).desc())
        .limit(n)
        .all()
    )
    session.close()
    return [{"resource_id": r, "cost": float(c)} for r, c in rows]
