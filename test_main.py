import unittest
from main import audit
class TestHeaders(unittest.TestCase):
    def test_missing(self):
        self.assertEqual(len(audit("HTTP/1.1 200 OK")),4)
    def test_good(self):
        self.assertEqual(audit("HTTP/1.1 200 OK\nContent-Security-Policy: default-src 'self'\nStrict-Transport-Security: max-age=31536000\nX-Content-Type-Options: nosniff\nReferrer-Policy: no-referrer"),[])
