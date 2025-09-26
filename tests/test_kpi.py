from api.app.kpi import monthly_cost_by_service

def test_monthly_cost_returns_dict():
    result = monthly_cost_by_service("2025-08")
    assert isinstance(result, dict)
    assert all(isinstance(v, float) for v in result.values())
