import csv
from pathlib import Path
import sys
import unittest

SKILL = Path(__file__).resolve().parents[1] / "skills/apple-foundation-models"
sys.path.insert(0, str(SKILL / "scripts"))
from measure import kappa, summarize


class Measurements(unittest.TestCase):
    def setUp(self):
        with (SKILL / "examples/trials.csv").open() as file:
            self.rows = list(csv.DictReader(file))

    def test_phase_weighted_cache_and_denominators(self):
        cold, restored, warm = summarize(self.rows)
        self.assertEqual([cold["phase"], restored["phase"], warm["phase"]], ["cold", "restored", "warm"])
        self.assertEqual(warm["cache_fraction"], 0.75)
        self.assertEqual(warm["output_per_second"], 50)
        self.assertEqual(warm["total_p95_ms"], 1550)
        self.assertEqual(warm["ttft_median_ms"], 190)
        self.assertEqual(warm["trials"], 5)
        self.assertEqual(warm["completed"], 4)
        self.assertEqual(warm["rating_pairs"], 4)
        self.assertEqual(warm["kappa"], 0.5)

    def test_no_guess_for_missing_or_degenerate_metrics(self):
        self.assertIsNone(kappa([]))
        self.assertIsNone(kappa([("A", "A")] * 4))
        self.assertEqual(kappa([("A", "B"), ("B", "A")]), -1)
        row, = summarize([self.rows[-2]])
        self.assertIsNone(row["total_p95_ms"])
        self.assertEqual(row["completed"], 0)
        zero, = summarize([dict(self.rows[0], input="0", cached="0", decode_ms="0")])
        self.assertIsNone(zero["cache_fraction"])
        self.assertIsNone(zero["output_per_second"])

    def test_reject_malformed_measurements(self):
        for edit in [dict(cached="801"), dict(output="-1"), dict(total_ms="nan"),
                     dict(ttft_ms="2000"), dict(expert=""), dict(status="typo")]:
            with self.subTest(edit=edit), self.assertRaises(ValueError):
                summarize([dict(self.rows[0], **edit)])

    def test_keep_variants_and_devices_separate(self):
        row = self.rows[0]
        self.assertEqual(len(summarize([row, dict(row, device="B"), dict(row, variant="v2")])), 3)
