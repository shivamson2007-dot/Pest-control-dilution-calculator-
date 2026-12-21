"""Unit tests for dilution.py. Run: python -m unittest discover -s tests -v"""

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from dilution import area_job, ready_reckoner, tank_mix


class TankMixTests(unittest.TestCase):
    def test_label_example(self):
        mix = tank_mix(dose_per_litre=2.1, tank_litres=15)
        self.assertAlmostEqual(mix.concentrate, 31.5)
        self.assertAlmostEqual(mix.water_litres, 15 - 0.0315)

    def test_zero_dose(self):
        self.assertEqual(tank_mix(0, 15).concentrate, 0)

    def test_negative_rejected(self):
        with self.assertRaises(ValueError):
            tank_mix(-1, 15)
        with self.assertRaises(ValueError):
            tank_mix(2.1, -15)


class AreaJobTests(unittest.TestCase):
    def test_area_example(self):
        job = area_job(dose_per_litre=2.1, area_m2=100,
                       rate_litres_per_m2=5, tank_litres=15)
        self.assertAlmostEqual(job.emulsion_litres, 500)
        self.assertAlmostEqual(job.concentrate, 1050)
        self.assertEqual(job.tank_refills, 34)  # ceil(500 / 15)

    def test_no_tank_size_no_refills(self):
        job = area_job(2.1, 100, 5)
        self.assertEqual(job.tank_refills, 0)

    def test_negative_rejected(self):
        with self.assertRaises(ValueError):
            area_job(2.1, -100, 5)


class ReckonerTests(unittest.TestCase):
    def test_common_tanks(self):
        rows = ready_reckoner(2.1)
        self.assertEqual([r.tank_litres for r in rows], [1, 5, 10, 15, 16, 20])
        self.assertAlmostEqual(rows[3].concentrate, 31.5)


if __name__ == "__main__":
    unittest.main()
