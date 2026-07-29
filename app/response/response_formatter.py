class ResponseFormatter:

    def format(self, state):

        query_result = state.get("query_result", [])
        insights = state.get("insights", [])

        # Generate a natural language answer
        if not query_result:
            answer = "No records were found for your query."

        elif (
            isinstance(query_result, list)
            and len(query_result) == 1
            and isinstance(query_result[0], dict)
        ):

            row = query_result[0]

            # Handle count queries
            if "count" in row:
                answer = (
                    f"There are {row['count']} records matching your query."
                )

            else:
                values = ", ".join(
                    f"{k}: {v}" for k, v in row.items()
                )

                answer = f"I found the following result: {values}."

        else:
            answer = (
                f"I found {len(query_result)} records matching your query."
            )

        return {
            "success": True,
            "answer": answer,
            "question": state["question"],
            "intent": state["intent"],
            "query": state["validated_query"],
            "analytics": {
                "kpis": state["kpis"],
                "statistics": state["statistics"],
                "insights": insights
            },
            "visualization": state["chart"],
            "data": query_result
        }


response_formatter = ResponseFormatter()