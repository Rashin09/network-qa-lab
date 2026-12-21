from pathlib import Path
from wan_check import check_wan, check_all
import pytest
import json
WAN_RECORD_FILE_PATH = Path(__file__).resolve().parent / "wan_records.json"
with open(WAN_RECORD_FILE_PATH, "r") as file:
    wan=json.load(file)

@pytest.mark.parametrize("record,result,reason", [
    # the seven cases you already had
    ({"name": "wan1", "status": "up", "latency_ms": 1.3, "loss_percent": 0}, "pass", "ok"),
    ({"name": "a", "status": "up", "latency_ms": 10}, "fail", "missing field: loss_percent"),
    ({"name": "a", "status": "up", "latency_ms": -4, "loss_percent": 0}, "fail", "invalid field: latency_ms"),
    ({"name": "a", "status": "down", "latency_ms": 10, "loss_percent": 0}, "fail", "status is down"),
    ({"name": "a", "status": "up", "latency_ms": 80, "loss_percent": 0}, "fail", "latency too high"),
    ({"name": "a", "status": "up", "latency_ms": 10, "loss_percent": 5}, "fail", "loss too high"),
    ({}, "fail", "missing field: name"),
    # status other than down
    ({"name": "a", "status": "standby", "latency_ms": 10, "loss_percent": 0}, "fail", "status is standby"),
    # invalid loss
    ({"name": "a", "status": "up", "latency_ms": 10, "loss_percent": -1}, "fail", "invalid field: loss_percent"),
    # latency limit: above 50 fails
    ({"name": "a", "status": "up", "latency_ms": 50, "loss_percent": 0}, "pass", "ok"),
    ({"name": "a", "status": "up", "latency_ms": 51, "loss_percent": 0}, "fail", "latency too high"),
    # loss limit: above 1 fails
    ({"name": "a", "status": "up", "latency_ms": 10, "loss_percent": 1}, "pass", "ok"),
    ({"name": "a", "status": "up", "latency_ms": 10, "loss_percent": 2}, "fail", "loss too high"),
    # loss validity limit: above 100 is invalid
    ({"name": "a", "status": "up", "latency_ms": 10, "loss_percent": 100}, "fail", "loss too high"),
    ({"name": "a", "status": "up", "latency_ms": 10, "loss_percent": 101}, "fail", "invalid field: loss_percent"),
])
def test_wan_check(record, result, reason):
    assert check_wan(record) == {"result": result, "reason": reason}





def test_count_failed_check():
    expected = [
    {"position": 2, "name": "wan2", "reason": "latency too high"},
    {"position": 3, "name": "wan3", "reason": "loss too high"},
    {"position": 4, "name": "wan4", "reason": "status is down"},
    {"position": 5, "name": "wan5", "reason": "missing field: latency_ms"},
    {"position": 6, "name": "wan6", "reason": "invalid field: latency_ms"},
                ]
    assert(check_all(wan)) == expected 


