import sqlite3

def detect_idle_resources(db_path="data/finops.db", threshold=0.1):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    query = """
    SELECT resource_id, service, usage_qty, cost
    FROM billing
    WHERE usage_qty <= ? AND cost > 0
    """
    cursor.execute(query, (threshold,))
    rows = cursor.fetchall()

    recommendations = []
    for r_id, service, usage, cost in rows:
        recommendations.append({
            "resource_id": r_id,
            "service": service,
            "usage_qty": usage,
            "cost": cost,
            "suggestion": "Consider rightsizing or terminating this idle resource.",
            "estimated_saving": round(cost, 2)
        })

    conn.close()
    return recommendations


def detect_missing_owner_tags(db_path="data/finops.db"):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    query = """
    SELECT r.resource_id, r.env, r.tags_json
    FROM resources r
    WHERE r.owner IS NULL OR r.owner = ''
    """
    cursor.execute(query)
    rows = cursor.fetchall()

    recommendations = []
    for r_id, env, tags in rows:
        recommendations.append({
            "resource_id": r_id,
            "env": env,
            "tags_json": tags,
            "suggestion": "Add owner tag to improve cost attribution.",
            "estimated_saving": 0
        })

    conn.close()
    return recommendations
