import unittest
from cache_key_simulator import build_key

class Tests(unittest.TestCase):
    def test_query_order_is_stable(self):
        _, first = build_key("https://EXAMPLE.com/x?b=2&a=1")
        _, second = build_key("https://example.com/x?a=1&b=2")
        self.assertEqual(first, second)

if __name__ == "__main__":
    unittest.main()
