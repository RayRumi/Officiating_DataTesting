import json
from pathlib import Path
import pytest
from jsonschema import validate

SCHEMA_PATH = Path("utils/")
DATA_DIR = Path("resources/jsonFiles/fromBson/tennis/tracking/")

@pytest.fixture
def tennis_event():
    file = next(DATA_DIR.glob("*.json"))
    payload = json.loads(file.read_text(encoding="utf-8"))

    if isinstance(payload, list):
        return payload[0]
    return payload

def test_rallydata_present(tennis_event):
    for frame in tennis_event["dataForTimes"]:
        rally = frame["data"].get("RallyData")
        assert rally is not None
        assert isinstance(rally["rallyId"], int)
        assert isinstance(rally["rallyCreationTime"], int)
