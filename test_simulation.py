import unittest
from main import Fluid, HeatExchanger


class HeatExchangerTests(unittest.TestCase):
    def setUp(self):
        self.hot = Fluid("Hot", 80.0, 0.2, 4180.0)
        self.cold = Fluid("Cold", 20.0, 0.3, 4180.0)

    def test_positive_heat_transfer(self):
        hx = HeatExchanger(self.hot, self.cold, 1000.0, "counter")
        self.assertGreater(hx.heat_transfer_rate, 0)

    def test_outlet_temperatures_are_physical(self):
        hx = HeatExchanger(self.hot, self.cold, 1000.0, "counter")
        th_out, tc_out = hx.outlet_temperatures
        self.assertLess(th_out, self.hot.inlet_temperature)
        self.assertGreater(tc_out, self.cold.inlet_temperature)
        self.assertGreater(th_out, tc_out)

    def test_counter_flow_more_effective_for_same_inputs(self):
        counter = HeatExchanger(self.hot, self.cold, 1000.0, "counter")
        parallel = HeatExchanger(self.hot, self.cold, 1000.0, "parallel")
        self.assertGreater(counter.effectiveness, parallel.effectiveness)

    def test_invalid_ua(self):
        with self.assertRaises(ValueError):
            HeatExchanger(self.hot, self.cold, 0, "counter")


if __name__ == "__main__":
    unittest.main()
