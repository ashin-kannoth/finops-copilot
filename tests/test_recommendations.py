from api.app.recommendations import detect_idle_resources

def test_idle_resource_detection():
    results = detect_idle_resources()
    assert isinstance(results, list)
    assert all("suggestion" in r for r in results)
