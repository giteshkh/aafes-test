"""Parse TEST_ROW_DATA ('k:v,k:v') exactly as the customer's Run_Config builds it."""
import os


def get_row_data():
    raw = os.environ.get("TEST_ROW_DATA", "")
    data = {}
    for pair in raw.split(","):
        if ":" in pair:
            key, value = pair.split(":", 1)
            data[key.strip()] = value.strip()
    return data
