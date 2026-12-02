from pathlib import Path
from capture_parser import*
TCP_OPEN_FILE = Path(__file__).resolve().parent / "tcp_open.txt"
with open(TCP_OPEN_FILE, "r",  encoding="utf-8") as file:
    tcp_open_text = file.read()
TCP_BLOCKED_FILE = Path(__file__).resolve().parent / "tcp_blocked.txt"
with open(TCP_BLOCKED_FILE, "r",  encoding="utf-8") as file:
    tcp_blocked_text = file.read()    
DNS_FILE = Path(__file__).resolve().parent / "dns.txt"
with open(DNS_FILE, "r",  encoding="utf-8") as file:
    dns_text = file.read()
tcp_open_packets = parse_tcp_packets(tcp_open_text)
tcp_blocked_packets = parse_tcp_packets(tcp_blocked_text)
handshake_result= handshake_complete(tcp_open_packets)
def test_parse_tcp_packets():

    assert(len(tcp_blocked_packets)) ==2
    assert(len(tcp_open_packets)) ==6
    assert tcp_open_packets[0]["src_ip"] == "192.13.1.3"
    assert tcp_open_packets[0]["dst_ip"] == "172.16.18.2"
    assert tcp_open_packets[0]["flags"] == "S"
    assert tcp_open_packets[1]["flags"] == "S."
    assert tcp_open_packets[2]["flags"] == "."

def test_empty_parse_tcp_packets():
    assert parse_tcp_packets("") ==[]
def test_handshake_status():
    assert (handshake_complete(tcp_open_packets))
    assert not (handshake_complete(tcp_blocked_packets))
def test_empty_handshake_status():
    assert handshake_complete([]) is  False 
def test_dns_result():
    dns_reply= dns_questions(dns_text)
   
    assert dns_reply[0]["record"] == "AAAA"
    assert dns_reply[0]["name"] == "example.com."
  
def test_dns_questions_empty():
    assert dns_questions("") == []
def test_dns_questions_one_entry():

    dns_count = dns_questions(dns_text)
    assert len(dns_count) ==1