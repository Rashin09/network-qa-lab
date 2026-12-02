from groundedness import unsupported_ips
import json
from pathlib import Path

def test_groundedness():

    SAMPLE_RESPONSE_FILE = Path(__file__).resolve().parent / "responses.json"
    SAMPLE_SOURCE_FILE = Path(__file__).resolve().parent / "source.txt"
    with open(SAMPLE_RESPONSE_FILE, "r",  encoding="utf-8") as file:
        answer=json.load(file)
    with open(SAMPLE_SOURCE_FILE, "r", encoding="utf-8") as file:
        source = file.read()
    bad_ips=[]    
    for item in answer:
       # print(item["answer"])
       bad_ips.append(unsupported_ips(item["answer"], source))
    assert bad_ips == [[], ['172.16.13.9'], ['10.0.0.53']]

def test_empty_anwsers():
    answer = "Hello"
    source = "The sub NSE WAN address is 172.16.13.2 and it applies source NAT in postrouting."
    assert unsupported_ips(answer, source) ==[]