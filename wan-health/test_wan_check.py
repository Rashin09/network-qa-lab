from pathlib import Path
from wan_check import check_wan, check_all
import json
WAN_RECORD_FILE_PATH = Path(__file__).resolve().parent / "wan_records.json"
with open(WAN_RECORD_FILE_PATH, "r") as file:
    wan=json.load(file)

def test_wan_check_pass():
    record = {"name": "wan1", "status": "up", "latency_ms": 1.3, "loss_percent": 0}
    assert check_wan(record)["result"]  == "pass" and check_wan(record)["reason"]  == "ok"

def test_wan_missing_field_loss_percent():
    record = {"name": "a", "status": "up", "latency_ms": 10}
    assert check_wan(record)["result"]  == "fail" and check_wan(record)["reason"]  == "missing field: loss_percent"     

def test_wan_invalid_field_latency():
    record ={"name": "a", "status": "up", "latency_ms": -4, "loss_percent": 0}
    assert check_wan(record)["result"]  == "fail" and check_wan(record)["reason"]  == "invalid field: latency_ms"

def test_status_check_down():
    record ={"name": "a", "status": "down", "latency_ms": 10, "loss_percent": 0} 
    assert check_wan(record)["result"]  == "fail" and check_wan(record)["reason"]  == "status is down"

def test_latency_too_high():
    record ={"name": "a", "status": "up", "latency_ms": 80, "loss_percent": 0} 
    assert check_wan(record)["result"]  == "fail" and check_wan(record)["reason"]  == "latency too high"

def test_loss_too_high():
    record ={"name": "a", "status": "up", "latency_ms": 10, "loss_percent": 5}
    assert check_wan(record)["result"]  == "fail" and check_wan(record)["reason"]  == "loss too high"

def test_empty_data():
     record = {}
     assert  check_wan(record)["result"]  == "fail" and check_wan(record)["reason"]  == "missing field: name"   


def test_count_failed_check():
    expected = [
    {"position": 2, "name": "wan2", "reason": "latency too high"},
    {"position": 3, "name": "wan3", "reason": "loss too high"},
    {"position": 4, "name": "wan4", "reason": "status is down"},
    {"position": 5, "name": "wan5", "reason": "missing field: latency_ms"},
    {"position": 6, "name": "wan6", "reason": "invalid field: latency_ms"},
                ]
    assert(check_all(wan)) == expected 


