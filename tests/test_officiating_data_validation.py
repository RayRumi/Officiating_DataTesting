import json
from pathlib import Path
import pytest
from jsonschema import validate

DATA_DIR = Path("resources/jsonFiles/fromBson/tennis/tracking/")

@pytest.fixture
def tennis_event():
    file = next(DATA_DIR.glob("*.json"))
    payload = json.loads(file.read_text(encoding="utf-8"))

    if isinstance(payload, list):
        return payload[0]
    return payload

# def test_tracking_officiating_schema_valid():
#     schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
#
#     for json_file in DATA_DIR.glob("*.json"):
#         payload = json.loads(json_file.read_text(encoding="utf-8"))
#
#         # Payload may be an array or object depending on conversion
#         if isinstance(payload, list):
#             for event in payload:
#                 validate(instance=event, schema=schema)
#         else:
#             validate(instance=payload, schema=schema)

def test_event_core_fields(tennis_event):
    assert isinstance(tennis_event["type"], int)
    assert isinstance(tennis_event["classification"], int)
    assert isinstance(tennis_event["isMaster"], bool)


def test_officiating_decisions_present(tennis_event):
    decisions = tennis_event.get("officiatingDecisions", [])
    assert len(decisions) > 0

    for d in decisions:
        assert "decision" in d
        assert "conf" in d
        assert isinstance(d["conf"], int)


def test_datafortimes_time_and_gameactive(tennis_event):
    times = []

    for frame in tennis_event["dataForTimes"]:
        assert frame["gameActive"] is True
        assert isinstance(frame["time"], int)
        times.append(frame["time"])

    assert times == sorted(times)


def test_ball_position(tennis_event):
    for frame in tennis_event["dataForTimes"]:
        pos = frame["ball"]["position"]
        assert isinstance(pos, list)
        assert len(pos) == 3
        assert all(isinstance(v, (int, float)) for v in pos)
