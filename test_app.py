from app import app

def test_home_says_hello():
    resp = app.test_client().get("/")
    assert resp.status_code == 200
    assert b"Hello from dhanya" in resp.data

def test_health():
    resp = app.test_client().get("/health")
    assert resp.get_json() == {"status": "ok"}
