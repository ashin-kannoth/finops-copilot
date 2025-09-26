def test_billing_table_exists():
    import sqlite3
    conn = sqlite3.connect("data/finops.db")
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='billing'")
    assert cursor.fetchone() is not None
    conn.close()
