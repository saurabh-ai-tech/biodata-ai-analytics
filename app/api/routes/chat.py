from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import Optional
from uuid import uuid4
import traceback

from app.graph.workflow import graph

router = APIRouter()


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

    # Optional: Send this from frontend to continue the same conversation
    thread_id: Optional[str] = Field(
        None,
        description="Conversation Thread ID",
        json_schema_extra={"example": "conversation-001"},
    )

    def get_query(self) -> str:
        text = self.message or self.question

        if not text or not text.strip():
            raise ValueError(
                "Payload must contain a non-empty 'message' or 'question'."
            )

        return text.strip()


@router.post("/chat")
async def chat(request: ChatRequest):
    try:
        user_query = request.get_query()

        # Reuse thread_id if provided, otherwise create a new one
        thread_id = request.thread_id or str(uuid4())

        config = {
            "configurable": {
                "thread_id": thread_id
            }
        }

        print("=" * 60)
        print("Thread ID:", thread_id)
        print("Config:", config)
        print("=" * 60)

        result = await graph.ainvoke(
        {"question": user_query},
        config=config,
        )

        response = result.get("response", {})

        return {
        "success": True,
        "thread_id": thread_id,
        "answer": response.get("answer"),
        "chart": response.get("visualization"),
        "table": response.get("data"),
        }

    except ValueError as err:
        raise HTTPException(
            status_code=400,
            detail=str(err)
        )

    except Exception as err:
        traceback.print_exc()

        raise HTTPException(
            status_code=500,
            detail=f"LangGraph execution error: {str(err)}"
        )