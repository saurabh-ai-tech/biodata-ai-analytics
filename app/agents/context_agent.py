class ContextAgent:

    async def execute(self, state):

        context = {
            "question": state["question"],
            "intent": state["intent"],
            "schema": state["schema"],
            "conversation_history": []
        }

        return context


context_agent = ContextAgent()