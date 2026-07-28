class ResponseFormatter:

    def format(self, state):

        return {
            "success": True,
            "question": state["question"],
            "intent": state["intent"],
            "query": state["validated_query"],
            "analytics": {
                "kpis": state["kpis"],
                "statistics": state["statistics"],
                "insights": state["insights"]
            },
            "visualization": state["chart"],
            "data": state["query_result"]
        }


response_formatter = ResponseFormatter()