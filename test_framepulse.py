import unittest
from framepulse import read_frames, summarize


class FrameTests(unittest.TestCase):
    def test_tail(self):
        stats = summarize([10] * 99 + [50])
        self.assertEqual(stats["one_percent_low_fps"], 20)
        self.assertEqual(stats["p99_ms"], 10)
        self.assertEqual(stats["over_budget_pct"], 1)

    def test_time_weighting(self):
        self.assertEqual(summarize([10, 30])["average_fps"], 50)

    def test_empty(self):
        with self.assertRaises(ValueError):
            summarize([])

    def test_capture(self):
        self.assertEqual(len(list(read_frames("baseline.csv"))), 300)
