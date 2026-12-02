"""Unit tests for the ten F1 qualifying exercises."""

import unittest
import f1_qualifying as f1


class TestQualifying(unittest.TestCase):
    def test_count_laps(self):
        self.assertEqual(f1.count_laps(f1.LAPS, "VER"), 2)
        self.assertEqual(f1.count_laps(f1.LAPS, "ALO"), 0)

    def test_fastest_lap(self):
        self.assertEqual(f1.fastest_lap(f1.LAPS, "VER"), 80.9)
        self.assertIsNone(f1.fastest_lap(f1.LAPS, "ALO"))

    def test_filter_tires(self):
        laps = f1.LAPS[:4]
        original = [lap[:] for lap in laps]
        self.assertEqual(f1.filter_tires(laps, "SOFT"), [laps[0], laps[2], laps[3]])
        self.assertEqual(laps, original)
        self.assertIsNot(f1.filter_tires(laps, "SOFT")[0], laps[0])

    def test_build_results(self):
        self.assertEqual(f1.build_results(f1.LAPS[:2], ["VER", "LEC", "ALO"]),
                         {"VER": [81.4], "LEC": [82.1], "ALO": []})

    def test_classify_drivers(self):
        self.assertEqual(f1.classify_drivers({"Z": [80], "A": [80], "B": []}),
                         [("A", 80), ("Z", 80)])

    def test_q1_elimination(self):
        self.assertEqual(f1.q1_elimination(f1.LAPS, f1.DRIVERS),
                         (["VER", "NOR", "LEC", "RUS"], ["PIA", "HAM"]))

    def test_best_compounds(self):
        self.assertEqual(f1.best_compounds([['A', 80, 'SOFT'], ['A', 80, 'HARD']], ['A', 'B']),
                         {'A': ('SOFT', 80)})

    def test_session_statistics(self):
        self.assertEqual(f1.session_statistics(f1.SESSIONS, ["VER", "HAM", "ALO"]),
                         {"VER": {"Q1": 81.4, "Q2": 80.9, "Q3": 80.5},
                          "HAM": {"Q1": 83.0}, "ALO": {}})

    def test_starting_grid(self):
        self.assertEqual(f1.starting_grid(f1.SESSIONS, f1.DRIVERS),
                         ["VER", "NOR", "LEC", "RUS", "PIA", "HAM"])

    def test_qualifying_report(self):
        self.assertEqual(f1.qualifying_report(f1.SESSIONS, f1.DRIVERS), {
            "grid": ["VER", "NOR", "LEC", "RUS", "PIA", "HAM"],
            "pole_position": "VER",
            "eliminated_q1": ["PIA", "HAM"],
            "eliminated_q2": ["RUS"],
            "fastest_laps": {"VER": 80.5, "LEC": 81.0, "HAM": 83.0,
                             "NOR": 80.8, "PIA": 82.5, "RUS": 81.7},
            "most_improved": "LEC"
        })


if __name__ == '__main__':
    unittest.main()
