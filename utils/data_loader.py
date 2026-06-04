"""JSON test data loading helpers."""

import json
from pathlib import Path


def load_test_data(filename: str) -> dict:
    path = Path("test_data") / filename
    return json.loads(path.read_text(encoding="utf-8"))
