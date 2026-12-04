"""Stub of the customer's MetricsParser (MySQL). No DB writes."""


class MetricsParser:
    @staticmethod
    def update_database(profiling_data, build_info, test_method_name, app_package):
        print(f"[stub] MetricsParser.update_database skipped for {test_method_name}")
