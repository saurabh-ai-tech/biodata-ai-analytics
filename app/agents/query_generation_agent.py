import json

from langchain_core.prompts import ChatPromptTemplate

from app.llm.gemini import llm
from app.prompts.query_generation_prompt import QUERY_GENERATION_PROMPT


class QueryGenerationAgent:

    def __init__(self):

        self.chain = (
            ChatPromptTemplate.from_template(
                QUERY_GENERATION_PROMPT
            )
            | llm
        )

    async def generate(self, question, schema):

        response = await self.chain.ainvoke(
            {
                "question": question,
                "schema": schema,
            }
        )

        # Extract raw content
        raw_text = response.content if hasattr(response, "content") else str(response)

        # Safely convert list content blocks to string if needed
        if isinstance(raw_text, list):
            raw_text = "".join(
                item.get("text", "") if isinstance(item, dict) else str(item)
                for item in raw_text
            )

        # Clean out Markdown code block fences (```json ... ```)
        cleaned_text = raw_text.strip()
        if cleaned_text.startswith("```"):
            cleaned_text = cleaned_text.split("\n", 1)[-1]   # Remove starting ``` / ```json
            cleaned_text = cleaned_text.rsplit("```", 1)[0]  # Remove ending ```
            cleaned_text = cleaned_text.strip()

        return json.loads(cleaned_text)


query_generation_agent = QueryGenerationAgent()