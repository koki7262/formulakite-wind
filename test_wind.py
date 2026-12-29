import unittest
from wind import summarize

class WindTest(unittest.TestCase):
    def test_wrap(self):
        r = summarize([{"speed_kt": 10,"direction_deg": 350,"gust_kt": 13},
                       {"speed_kt": 14,"direction_deg": 10,"gust_kt": 18}])
        self.assertEqual(r["mean_direction_deg"], 0)
        self.assertEqual(r["mean_speed_kt"], 12)
        self.assertEqual(r["max_gust_kt"], 18)
    def test_opposite(self):
        self.assertIsNone(summarize([{"speed_kt": 10,"direction_deg": 90},
                                     {"speed_kt": 10,"direction_deg": 270}])["mean_direction_deg"])
    def test_calm(self):
        self.assertIsNone(summarize([{"speed_kt": 0,"direction_deg": 15}])["mean_direction_deg"])
    def test_invalid(self):
        with self.assertRaises(ValueError):
            summarize([{"speed_kt": -1,"direction_deg": 0}])
        with self.assertRaises(ValueError):
            summarize([])
