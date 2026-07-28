from statistics import mean


class StatisticsEngine:

    def generate(self, data):

        statistics = {}

        numeric = {}

        for document in data:

            for key, value in document.items():

                if isinstance(value, (int, float)):

                    numeric.setdefault(
                        key,
                        []
                    ).append(value)

        for field, values in numeric.items():

            statistics[field] = {

                "sum": sum(values),

                "average": mean(values),

                "minimum": min(values),

                "maximum": max(values)

            }

        return statistics


statistics_engine = StatisticsEngine()