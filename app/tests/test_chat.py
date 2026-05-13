from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert "status" in r.json()

def test_chat():
    r = client.post("/chat", json={"message": "Olá"})
    assert r.status_code == 200
    data = r.json()
    assert "provider" in data
    assert "answer" in data
    assert len(data["answer"]) > 0