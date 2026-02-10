from google import genai
from app.core.config import settings

class LLMService:
    def __init__(self):
        self.api_key = settings.GEMINI_API_KEY
        self.model = settings.LLM_MODEL
        self.client = None
        
        if self.api_key:
            self.client = genai.Client(api_key=self.api_key)

    async def generate(self, prompt: str) -> str:
        if not self.client:
             return f"DEMO MODE (No API Key): Generated response for: {prompt}"
        
        try:
            response = self.client.models.generate_content(
                model=self.model, contents=prompt
            )
            return response.text
        except Exception as e:
            return f"Error calling Gemini: {str(e)}"
