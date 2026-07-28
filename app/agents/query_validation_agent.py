import json
import re

from langchain_core.prompts import ChatPromptTemplate

from app.llm.gemini import llm
from app.prompts.query_validation_prompt import QUERY_VALIDATION_PROMPT


class QueryValidationAgent:

    def __init__(self):

        self.chain = (
            ChatPromptTemplate.from_template(
                QUERY_VALIDATION_PROMPT
            )
            | llm
        )

    async def validate(self, schema, query):

        response = await self.chain.ainvoke(
            {
                "schema": schema,
                "query": query,
            }
        )

        # Extract content safely
        raw_content = response.content if hasattr(response, "content") else response

        # Convert list of content blocks to string if necessary
        if isinstance(raw_content, list):
            raw_text = "".join(
                item.get("text", "") if isinstance(item, dict) else str(item)
                for item in raw_content
            )
        else:
            raw_text = str(raw_content)

        raw_text = raw_text.strip()

        # Extract content inside markdown code blocks if present
        markdown_match = re.search(r"```(?:json)?\s*([\s\S]*?)\s*```", raw_text)
        if markdown_match:
            raw_text = markdown_match.group(1).strip()

        try:
            return json.loads(raw_text)
        except json.JSONDecodeError:
            return {
                "valid": False,
                "reason": f"Failed to parse validator output as JSON. Raw output was: {raw_text}",
                "query": query,
            }


query_validation_agent = QueryValidationAgent()