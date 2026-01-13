from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_chat():
    res = client.post("/chat", json={
        "problem": "Find longest substring without repeating characters",
        "question": "How do I approach it?",
        "conversation_id": "t1"
    })
    assert res.status_code == 200
    assert "pattern" in res.json()
