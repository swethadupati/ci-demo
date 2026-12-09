from app import app

client = app.test_client()          # a fake browser for testing

def test_health():
    assert client.get("/api/health").get_json()["status"] == "ok"

def test_square():
    assert client.get("/api/square/7").get_json()["result"] == 50

def test_bad_input():
    assert client.get("/api/square/abc").status_code == 404
