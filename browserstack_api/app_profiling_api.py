"""Stub of the customer's BrowserStackApi (profiling API).

Returns no data so conftest.cleanup_method takes its normal
'no running build found' early-exit path.
"""


class BrowserStackApi:
    @staticmethod
    def get_running_build_id():
        return None

    @staticmethod
    def get_running_build_name():
        return None

    @staticmethod
    def get_profiling_data(build_id, session_id):
        return None
