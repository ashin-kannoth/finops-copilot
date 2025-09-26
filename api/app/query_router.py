import re
from .kpi import monthly_cost_by_service, six_month_trend, top_n_cost_drivers

def route_query(query: str):
    q = query.lower()

    # --- Six month trend ---
    if "six month" in q and "trend" in q:
        return {"trend": six_month_trend()}

    # --- Monthly cost ---
    month_match = re.search(r"(20\d{2}-\d{2})", q)  # match YYYY-MM
    if "monthly cost" in q or "service" in q or "spend" in q:
        if month_match:
            month = month_match.group(1)
            return {"month": month, "cost_by_service": monthly_cost_by_service(month)}
        else:
            return {"error": "Please specify a month in YYYY-MM format (e.g., 2025-04)"}

    # --- Top cost drivers ---
    if "top" in q and ("drivers" in q or "resources" in q):
        n_match = re.search(r"top (\d+)", q)
        n = int(n_match.group(1)) if n_match else 5
        if month_match:
            month = month_match.group(1)
            return {"month": month, "top_drivers": top_n_cost_drivers(month, n)}
        else:
            return {"error": "Please specify a month in YYYY-MM format for top drivers."}

    # --- Default fallback ---
    return {"info": "I didn’t understand. Try asking about 'monthly cost 2025-04', 'six month trend', or 'top 5 drivers 2025-04'."}
