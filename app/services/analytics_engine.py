from statistics import mean


class AnalyticsEngine:

    def generate(self, data: list):

        if not data:
            return {
                "total_records": 0,
                "summary": {}
            }

        summary = {}

        summary["total_records"] = len(data)

        numeric_fields = {}

        for document in data:

            for key, value in document.items():

                if isinstance(value, (int, float)):

                    numeric_fields.setdefault(
                        key,
                        []
                    ).append(value)

        metrics = {}

        for field, values in numeric_fields.items():

            metrics[field] = {
                "count": len(values),
                "sum": sum(values),
                "average": mean(values),
                "minimum": min(values),
                "maximum": max(values)
            }

        return {
            "total_records": len(data),
            "summary": metrics
        }


analytics_engine = AnalyticsEngine()