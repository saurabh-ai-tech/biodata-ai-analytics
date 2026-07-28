from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import Optional

# 1. Import your compiled LangGraph workflow
# (Adjust this import path if your compiled graph lives in app.graph.workflow or app.graph.builder)
from app.graph.workflow import graph


router = APIRouter()


# 2. Define Pydantic request model to support both 'message' and 'question'
class ChatRequest(BaseModel):
    message: Optional[str] = Field(
        None,
        description="The user query or prompt",
        json_schema_extra={"example": "How many blogs are in the database?"},
    )
    question: Optional[str] = Field(
        None,
        description="Alias for message",
        json_schema_extra={"example": "How many blogs are in the database?"},
    )

    def get_query(self) -> str:
        """Returns whichever text field was populated."""
        text = self.message or self.question
        if not text or not text.strip():
            raise ValueError("Payload must contain a non-empty 'message' or 'question'.")
        return text.strip()


@router.post("/chat")
async def chat(request: ChatRequest):
    try:
        user_query = request.get_query()
    except ValueError as err:
        raise HTTPException(status_code=400, detail=str(err))

    try:
        # Run your LangGraph pipeline
        result = await graph.ainvoke({"question": user_query})
        return result
    except Exception as err:
        # Prevents unhandled 500 crashes and returns clear JSON errors
        raise HTTPException(
            status_code=500,
            detail=f"LangGraph execution error: {str(err)}"
        )