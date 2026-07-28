from langchain_core.prompts import ChatPromptTemplate

from app.llm.gemini import llm
from app.prompts.intent_prompts import INTENT_PROMPT


class IntentAgent:

    def __init__(self):

        self.chain = (
            ChatPromptTemplate.from_template(INTENT_PROMPT)
            | llm
        )

    async def classify(self, question: str):

        response = await self.chain.ainvoke(
            {
                "question": question
            }
        )

        content = response.content
        if isinstance(content, list):
            # If content is a list of blocks, extract and combine the text
            content = "".join(
                item.get("text", "") if isinstance(item, dict) else str(item)
                for item in content
            )

        return content.strip()


intent_agent = IntentAgent()