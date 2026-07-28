from app.services.chart_selector import chart_selector
from app.services.chart_builder import chart_builder
from app.services.chart_formatter import chart_formatter


class VisualizationGenerator:

    def generate(
        self,
        query_result,
        statistics,
    ):

        chart_type = chart_selector.select(
            query_result,
            statistics,
        )

        chart = chart_builder.build(
            chart_type,
            query_result,
        )

        return chart_formatter.format(
            chart
        )


visualization_generator = VisualizationGenerator()