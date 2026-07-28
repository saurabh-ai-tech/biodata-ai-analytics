from fastapi import APIRouter

from app.agents.intent_agent import intent_agent

router = APIRouter()


@router.post("/intent")
async def classify(payload: dict):

    question = payload["question"]

    intent = await intent_agent.classify(question)

    return {
        "question": question,
        "intent": intent
    }