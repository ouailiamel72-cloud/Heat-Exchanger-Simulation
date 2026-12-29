"""Heat Exchanger Simulation - OOP core model.

Implements the Effectiveness-NTU method for parallel-flow and
counter-flow heat exchangers.
"""
from dataclasses import dataclass
import math


@dataclass
class Fluid:
    name: str
    inlet_temperature: float  # deg C
    mass_flow_rate: float    # kg/s
    specific_heat: float     # J/(kg.K)

    def __post_init__(self):
        if self.mass_flow_rate <= 0:
            raise ValueError("Mass flow rate must be positive.")
        if self.specific_heat <= 0:
            raise ValueError("Specific heat must be positive.")

    @property
    def heat_capacity_rate(self) -> float:
        return self.mass_flow_rate * self.specific_heat


class HeatExchanger:
    def __init__(self, hot_fluid: Fluid, cold_fluid: Fluid,
                 UA: float, arrangement: str = "counter"):
        if hot_fluid.inlet_temperature <= cold_fluid.inlet_temperature:
            raise ValueError("Hot-fluid inlet temperature must exceed cold-fluid inlet temperature.")
        if UA <= 0:
            raise ValueError("UA must be positive.")
        if arrangement not in ("counter", "parallel"):
            raise ValueError("Arrangement must be 'counter' or 'parallel'.")
        self.hot = hot_fluid
        self.cold = cold_fluid
        self.UA = float(UA)
        self.arrangement = arrangement

    @property
    def Cmin(self):
        return min(self.hot.heat_capacity_rate, self.cold.heat_capacity_rate)

    @property
    def Cmax(self):
        return max(self.hot.heat_capacity_rate, self.cold.heat_capacity_rate)

    @property
    def capacity_ratio(self):
        return self.Cmin / self.Cmax

    @property
    def NTU(self):
        return self.UA / self.Cmin

    @property
    def effectiveness(self):
        ntu = self.NTU
        cr = self.capacity_ratio
        if self.arrangement == "parallel":
            return (1.0 - math.exp(-ntu * (1.0 + cr))) / (1.0 + cr)
        if abs(cr - 1.0) < 1e-10:
            return ntu / (1.0 + ntu)
        e = math.exp(-ntu * (1.0 - cr))
        return (1.0 - e) / (1.0 - cr * e)

    @property
    def maximum_heat_transfer(self):
        delta_t = self.hot.inlet_temperature - self.cold.inlet_temperature
        return self.Cmin * delta_t

    @property
    def heat_transfer_rate(self):
        return self.effectiveness * self.maximum_heat_transfer

    @property
    def outlet_temperatures(self):
        q = self.heat_transfer_rate
        th_out = self.hot.inlet_temperature - q / self.hot.heat_capacity_rate
        tc_out = self.cold.inlet_temperature + q / self.cold.heat_capacity_rate
        return th_out, tc_out

    def results(self):
        th_out, tc_out = self.outlet_temperatures
        return {
            "arrangement": self.arrangement,
            "NTU": self.NTU,
            "capacity_ratio": self.capacity_ratio,
            "effectiveness": self.effectiveness,
            "Q_max_W": self.maximum_heat_transfer,
            "Q_W": self.heat_transfer_rate,
            "hot_outlet_C": th_out,
            "cold_outlet_C": tc_out,
        }


def demo():
    hot = Fluid("Hot fluid", 80.0, 0.2, 4180.0)
    cold = Fluid("Cold fluid", 20.0, 0.3, 4180.0)
    for mode in ("counter", "parallel"):
        hx = HeatExchanger(hot, cold, UA=1000.0, arrangement=mode)
        r = hx.results()
        print(f"\n{mode.upper()}-FLOW HEAT EXCHANGER")
        print("-" * 34)
        print(f"NTU: {r['NTU']:.3f}")
        print(f"Capacity ratio (Cr): {r['capacity_ratio']:.3f}")
        print(f"Effectiveness: {r['effectiveness']:.3f}")
        print(f"Heat transferred: {r['Q_W']:.2f} W")
        print(f"Hot outlet temperature: {r['hot_outlet_C']:.2f} °C")
        print(f"Cold outlet temperature: {r['cold_outlet_C']:.2f} °C")


if __name__ == "__main__":
    demo()
