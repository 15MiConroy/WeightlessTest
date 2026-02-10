from fastapi import APIRouter, Depends
from pydantic import BaseModel
from app.services.llm import LLMService

router = APIRouter()

class GenerateRequest(BaseModel):
    prompt: str

class GenerateResponse(BaseModel):
    response: str

@router.post("/generate", response_model=GenerateResponse)
async def generate_text(request: GenerateRequest):
    service = LLMService()
    result = await service.generate(request.prompt)
    return GenerateResponse(response=result)
