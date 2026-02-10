import pytest
from unittest.mock import patch, MagicMock
from app.services.llm import LLMService
from app.core.config import settings

@pytest.mark.asyncio
async def test_llm_service_no_key():
    # Ensure no API key is set
    settings.GEMINI_API_KEY = None
    service = LLMService()
    response = await service.generate("Test prompt")
    assert "DEMO MODE" in response

@pytest.mark.asyncio
async def test_llm_service_with_key():
    # Mock settings
    settings.GEMINI_API_KEY = "fake_key"
    
    with patch("google.genai.Client") as MockClient:
        # Setup mock return
        mock_instance = MockClient.return_value
        mock_instance.models.generate_content.return_value.text = "Gemini response"
        
        service = LLMService()
        response = await service.generate("Test prompt")
        
        assert response == "Gemini response"
