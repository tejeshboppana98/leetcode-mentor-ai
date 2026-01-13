from fastapi import APIRouter
from pydantic import BaseModel
from app.services.pattern_detector import detect_pattern
from app.services.memory_service import store_memory, retrieve_memory
from app.services.prompt_builder import build_prompt
from app.services.llm_service import query_llm

router = APIRouter(prefix="/chat")

class ChatRequest(BaseModel):
    problem: str
    question: str
    conversation_id: str

@router.post("")
def chat(req: ChatRequest):
    pattern = detect_pattern(req.problem)
    past_context = retrieve_memory(req.conversation_id, req.question)
    prompt = build_prompt(
        problem=req.problem,
        question=req.question,
        pattern=pattern,
        memory=past_context
    )
    response = query_llm(prompt)
    store_memory(req.conversation_id, req.question, response)
    return {
        "pattern": pattern,
        "response": response
    }