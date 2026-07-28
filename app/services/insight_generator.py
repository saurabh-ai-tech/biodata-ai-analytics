class InsightGenerator:

    def generate(
        self,
        kpis,
        statistics,
    ):

        insights = []

        insights.append(
            f"Total Records : {kpis['total_records']}"
        )

        for field, value in statistics.items():

            insights.append(

                f"{field} average is {value['average']}"

            )

        return insights


insight_generator = InsightGenerator()