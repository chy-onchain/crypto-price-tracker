import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from crypto_tracker import format_row


class FormatRowTest(unittest.TestCase):
    def test_positive_change(self):
        row = format_row(
            "bitcoin", {"usd": 97123.45, "idr": 1571234567, "usd_24h_change": 2.34}
        )
        self.assertIn("BTC", row)
        self.assertIn("$97,123.45", row)
        self.assertIn("▲ +2.34%", row)

    def test_negative_change(self):
        row = format_row(
            "ethereum", {"usd": 3456.78, "idr": 55987654, "usd_24h_change": -1.12}
        )
        self.assertIn("ETH", row)
        self.assertIn("▼ -1.12%", row)

    def test_missing_values(self):
        row = format_row("unknowncoin", {})
        self.assertIn("UNKNOWNCOIN", row.upper())


if __name__ == "__main__":
    unittest.main()
