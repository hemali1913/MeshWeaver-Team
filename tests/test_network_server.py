"""Week 1/2 UDP server tests for PING, JOIN and malformed datagrams."""
import json
import unittest
from network.network_server import UDPServer

class FakeTransport:
    def __init__(self): self.sent=[]
    def sendto(self,data,addr): self.sent.append((data,addr))

class UDPServerTests(unittest.TestCase):
    def setUp(self):
        self.server=UDPServer(); self.server.transport=FakeTransport()
        self.addr=("127.0.0.1",54321)
    def response(self):
        raw,addr=self.server.transport.sent[-1]
        self.assertEqual(addr,self.addr)
        return json.loads(raw.decode("utf-8"))
    def test_ping_returns_pong(self):
        self.server.datagram_received(b'{"type":"PING"}',self.addr)
        self.assertEqual(self.response()["type"],"PONG")
    def test_join_returns_node_info(self):
        self.server.datagram_received(b'{"type":"JOIN"}',self.addr)
        result=self.response()
        self.assertEqual(result["type"],"JOIN_RESPONSE")
        self.assertEqual(len(result["node_info"]["node_id"]),40)
    def test_invalid_json_returns_error(self):
        self.server.datagram_received(b'not-json',self.addr)
        self.assertEqual(self.response()["type"],"ERROR")
    def test_non_object_json_returns_error(self):
        self.server.datagram_received(b'[]',self.addr)
        self.assertEqual(self.response()["type"],"ERROR")
    def test_unknown_message_returns_error(self):
        self.server.datagram_received(b'{"type":"HELLO"}',self.addr)
        self.assertEqual(self.response()["type"],"ERROR")
    def test_oversized_datagram_returns_error(self):
        self.server.datagram_received(b'x'*65508,self.addr)
        self.assertEqual(self.response()["type"],"ERROR")

if __name__=="__main__": unittest.main()
