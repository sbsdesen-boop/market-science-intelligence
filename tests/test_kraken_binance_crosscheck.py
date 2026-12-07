import csv
import sys
import tempfile
import unittest
import zipfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import compare_kraken_binance_2025_03_02 as tool


class CrossCheckTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def write_csv(self, name, rows):
        path = self.root / name
        with path.open("w", newline="", encoding="utf-8") as f:
            csv.writer(f).writerows(rows)
        return path

    def test_daily_exact_timestamp_match_and_return(self):
        start = datetime(2025, 2, 28, tzinfo=timezone.utc)
        kraken, binance = [], []
        for i, close in enumerate((100.0, 110.0, 130.0, 120.0)):
            ts = int((start.replace() + __import__("datetime").timedelta(days=i)).timestamp())
            kraken.append([ts, close, close * 1.1, close * 0.9, close, 1000, 50])
            ms = ts * 1000
            binance.append([ms, close, close * 1.1, close * 0.9, close, 1000, "0", 100000, 60, 0, 0, "0"])
        kp = self.write_csv("kraken.csv", kraken)
        bp = self.write_csv("binance.csv", binance)
        k = tool.load_kraken(kp)
        b = tool.load_binance(bp)
        rows = tool.compare_pair("ADA", "1d", k, b)
        self.assertEqual(len(rows), 3)
        self.assertEqual(rows[0]["open_time_utc"], "2025-03-01T00:00:00Z")
        self.assertAlmostEqual(rows[1]["kraken_close_return_pct"], (130 / 110 - 1) * 100)
        self.assertEqual(rows[0]["kraken_pair"], "ADA/USD")
        self.assertEqual(rows[0]["binance_symbol"], "ADAUSDT")

    def test_duplicate_timestamps_rejected(self):
        row = [1740787200, 1, 1.1, 0.9, 1, 10, 2]
        path = self.write_csv("duplicate.csv", [row, row])
        with self.assertRaisesRegex(ValueError, "duplicate candle timestamp"):
            tool.load_kraken(path)

    def test_invalid_ohlc_rejected(self):
        path = self.write_csv("bad.csv", [[1740787200, 1, 0.8, 0.9, 1, 10, 2]])
        with self.assertRaisesRegex(ValueError, "high violates OHLC invariant"):
            tool.load_kraken(path)

    def test_single_csv_zip_supported(self):
        row = [1740787200000, 1, 1.1, 0.9, 1, 10, "0", 10, 2, 0, 0, "0"]
        raw = self.root / "inside.csv"
        with raw.open("w", newline="") as f:
            csv.writer(f).writerow(row)
        zpath = self.root / "vision.zip"
        with zipfile.ZipFile(zpath, "w") as zf:
            zf.write(raw, arcname="inside.csv")
        self.assertEqual(len(tool.load_binance(zpath)), 1)


if __name__ == "__main__":
    unittest.main()
