import re
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_version():
    r = client.get("/version")
    assert r.status_code == 200
    assert re.fullmatch(r"[0-9]+\.[0-9]+", r.json()["version"])
