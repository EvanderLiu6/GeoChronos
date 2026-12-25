import json
import unittest
from pathlib import Path
from score import haversine, score, parse_timestamp

class ScoreTests(unittest.TestCase):
    def test_zero_and_dateline(self):
        self.assertEqual(haversine(0, 0, 0, 0), 0)
        self.assertAlmostEqual(haversine(0, 179.9, 0, -179.9), 22239.016, places=2)

    def test_timestamp_requires_offset(self):
        with self.assertRaises(ValueError):
            parse_timestamp("2025-01-01T00:00:00")

    def test_midnight(self):
        result = score({"prediction": {"timestamp": "2025-01-01T23:59:59+09:00"},
                        "reference": {"timestamp": "2025-01-02T00:00:01+09:00"}})
        self.assertEqual(result["date_error_days"], 1)
        self.assertEqual(result["clock_error_s"], 2)
        self.assertEqual(result["instant_error_s"], 2)
        self.assertIsNone(result["location_error_m"])

    def test_offset(self):
        result = score({"prediction": {"timestamp": "2025-01-01T09:00:00+09:00"},
                        "reference": {"timestamp": "2025-01-01T00:00:00+00:00"}})
        self.assertEqual(result["instant_error_s"], 0)

    def test_takaoka(self):
        path = Path(__file__).resolve().parents[1] / "cases/takaoka-001/case.json"
        result = score(json.loads(path.read_text(encoding="utf-8")))
        self.assertAlmostEqual(result["location_error_m"], 521, delta=2)
        self.assertEqual(result["instant_error_s"], 226)
        self.assertEqual(result["signed_instant_error_s"], -226)
        self.assertEqual(result["date_error_days"], 0)
        self.assertEqual(result["focal_length_error_mm"], 0.5)
        self.assertFalse(result["interval_coverage"]["location"])

if __name__ == "__main__":
    unittest.main()
