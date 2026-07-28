class KPIGenerator:

    def generate(self, data):

        return {
            "total_records": len(data)
        }


kpi_generator = KPIGenerator()