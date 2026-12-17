from fastapi.testclient import TestClient
from jarvis.main import app
from pytest import MonkeyPatch

test_client = TestClient(app)

def test_chat_valid_message(monkeypatch: MonkeyPatch) -> None:
    async def fake_generate_reply(message: str) -> str:
        return f"Mocked Ishtar reply to: {message}"
    
    monkeypatch.setattr("jarvis.api.chat.generate_reply", fake_generate_reply)

    response = test_client.post("/chat", json={"message": "Hello, Ishtar!"})
    assert response.status_code == 200
    data = response.json()
    assert data["message"] == "Mocked Ishtar reply to: Hello, Ishtar!"
    assert "timestamp" in data

def test_chat_empty_message() -> None:
    response = test_client.post("/chat", json={"message": ""})
    assert response.status_code == 422
    data = response.json()
    assert data["detail"][0]["msg"] == "String should have at least 1 character"
    assert data["detail"][0]["type"] == "string_too_short"
    assert "timestamp" not in data