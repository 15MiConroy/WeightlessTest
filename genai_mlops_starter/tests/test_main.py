from fastapi.testclient import TestClient
from app.main import app

from unittest.mock import patch, AsyncMock

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to GenAI MLOps Starter"}

@patch("app.services.llm.LLMService.generate")
def test_generate_text(mock_generate):
    mock_generate.return_value = "Mocked response"
    response = client.post("/api/v1/generate", json={"prompt": "Hello"})
    assert response.status_code == 200
    assert "response" in response.json()
    assert response.json()["response"] == "Mocked response"
