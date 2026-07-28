class ChartBuilder:

    def build(
        self,
        chart_type,
        data,
    ):

        return {

            "type": chart_type,

            "data": data

        }


chart_builder = ChartBuilder()