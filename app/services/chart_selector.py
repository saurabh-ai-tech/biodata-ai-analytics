class ChartSelector:

    def select(
        self,
        query_result,
        statistics,
    ):

        if not query_result:
            return "table"

        first = query_result[0]

        numeric = 0

        for value in first.values():

            if isinstance(value, (int, float)):

                numeric += 1

        if numeric >= 2:
            return "scatter"

        if numeric == 1:
            return "bar"

        return "table"


chart_selector = ChartSelector()