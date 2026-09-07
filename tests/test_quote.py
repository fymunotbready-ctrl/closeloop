import unittest
from src.quote import Device, site_watt_hours, suggest_system


class QuoteTests(unittest.TestCase):
    def test_ten_lights(self):
        devices = [Device("light", 10, 5) for _ in range(10)]
        self.assertEqual(site_watt_hours(devices), 500)

    def test_fridge_all_day(self):
        self.assertEqual(Device("fridge", 100, 24).watt_hours(), 2400)

    def test_panel_math(self):
        out = suggest_system(450, sun_hours=4.5)
        self.assertEqual(out["panel_w_suggested"], 100.0)


if __name__ == "__main__":
    unittest.main()
