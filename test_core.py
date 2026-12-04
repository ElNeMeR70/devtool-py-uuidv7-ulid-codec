import unittest
from core import uuid_v7, decode_uuid_v7_ms, generate_ulid

class TestUuidV7(unittest.TestCase):
    def test_monotonic_and_decode(self):
        u1 = uuid_v7(1700000000123)
        u2 = uuid_v7(1700000000999)
        self.assertLess(u1, u2)
        self.assertEqual(decode_uuid_v7_ms(u1), 1700000000123)
        self.assertEqual(len(generate_ulid(1700000000123)), 26)

if __name__ == "__main__":
    unittest.main()
