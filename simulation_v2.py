
import math
import numpy as np
import matplotlib.pyplot as plt


# =================================
# 1. FLUID CLASS
# =================================

class Fluid:

    def __init__(self, name, temperature, mass_flow, cp):

        if mass_flow <= 0 or cp <= 0:
            raise ValueError("Mass flow and Cp must be positive")

        self.name = name
        self.temperature = temperature
        self.mass_flow = mass_flow
        self.cp = cp

    def heat_capacity_rate(self):
        return self.mass_flow * self.cp


# =================================
# 2. HEAT EXCHANGER CLASS
# =================================

class HeatExchanger:

    def __init__(self, hot, cold, UA):

        if UA <= 0:
            raise ValueError("UA must be positive")

        if hot.temperature <= cold.temperature:
            raise ValueError("Hot fluid must be hotter")

        self.hot = hot
        self.cold = cold
        self.UA = UA

    def calculate_NTU(self):

        Cmin = min(
            self.hot.heat_capacity_rate(),
            self.cold.heat_capacity_rate()
        )

        return self.UA / Cmin

    def calculate_effectiveness(self):

        Ch = self.hot.heat_capacity_rate()
        Cc = self.cold.heat_capacity_rate()

        Cmin = min(Ch, Cc)
        Cmax = max(Ch, Cc)

        Cr = Cmin / Cmax
        NTU = self.calculate_NTU()

        if abs(Cr - 1) < 1e-9:
            return NTU / (1 + NTU)

        return (
            1 - math.exp(-NTU * (1 - Cr))
        ) / (
            1 - Cr * math.exp(-NTU * (1 - Cr))
        )

    def calculate_heat(self):

        Cmin = min(
            self.hot.heat_capacity_rate(),
            self.cold.heat_capacity_rate()
        )

        delta_T = self.hot.temperature - self.cold.temperature

        Qmax = Cmin * delta_T

        return self.calculate_effectiveness() * Qmax

    def calculate_outlet_temperatures(self):

        Q = self.calculate_heat()

        Th_out = (
            self.hot.temperature
            - Q / self.hot.heat_capacity_rate()
        )

        Tc_out = (
            self.cold.temperature
            + Q / self.cold.heat_capacity_rate()
        )

        return Th_out, Tc_out

    # =================================
    # 3. ENERGY BALANCE
    # =================================

    def energy_balance(self):

        Th_out, Tc_out = self.calculate_outlet_temperatures()

        Q_hot = self.hot.heat_capacity_rate() * (
            self.hot.temperature - Th_out
        )

        Q_cold = self.cold.heat_capacity_rate() * (
            Tc_out - self.cold.temperature
        )

        return Q_hot, Q_cold

    # =================================
    # 4. TEMPERATURE PROFILE
    # =================================

    def plot_temperature_profile(self):

        Th_out, Tc_out = self.calculate_outlet_temperatures()

        x = np.linspace(0, 1, 100)

        Th = self.hot.temperature + (
            Th_out - self.hot.temperature
        ) * x

        Tc = Tc_out + (
            self.cold.temperature - Tc_out
        ) * x

        plt.figure(figsize=(9, 5))

        plt.plot(x, Th, label="Hot Fluid")
        plt.plot(x, Tc, label="Cold Fluid")

        plt.xlabel("Normalized Length")
        plt.ylabel("Temperature (C)")
        plt.title("Temperature Profile")

        plt.legend()
        plt.grid()
        plt.tight_layout()
        plt.show()

    # =================================
    # 5. EFFECTIVENESS VS NTU
    # =================================

    def plot_effectiveness_vs_NTU(self):

        Ch = self.hot.heat_capacity_rate()
        Cc = self.cold.heat_capacity_rate()

        Cmin = min(Ch, Cc)
        Cmax = max(Ch, Cc)

        Cr = Cmin / Cmax

        NTU_values = np.linspace(0.01, 5, 200)
        efficiencies = []

        for NTU in NTU_values:

            if abs(Cr - 1) < 1e-9:
                eff = NTU / (1 + NTU)

            else:
                eff = (
                    1 - math.exp(-NTU * (1 - Cr))
                ) / (
                    1 - Cr * math.exp(-NTU * (1 - Cr))
                )

            efficiencies.append(eff)

        plt.figure(figsize=(9, 5))

        plt.plot(NTU_values, efficiencies)

        plt.xlabel("NTU")
        plt.ylabel("Effectiveness")
        plt.title("Effectiveness vs NTU")

        plt.grid()
        plt.tight_layout()
        plt.show()

    # =================================
    # 6. HEAT TRANSFER VS UA
    # =================================

    def plot_heat_vs_UA(self):

        UA_values = np.linspace(100, 5000, 100)

        Q_values = []

        for UA in UA_values:

            exchanger = HeatExchanger(
                self.hot,
                self.cold,
                UA
            )

            Q_values.append(exchanger.calculate_heat())

        plt.figure(figsize=(9, 5))

        plt.plot(UA_values, Q_values)

        plt.xlabel("UA (W/K)")
        plt.ylabel("Heat Transfer Rate (W)")
        plt.title("Heat Transfer vs UA")

        plt.grid()
        plt.tight_layout()
        plt.show()


# =================================
# 7. MAIN PROGRAM
# =================================

hot = Fluid("Hot Fluid", 80, 0.2, 4180)
cold = Fluid("Cold Fluid", 20, 0.3, 4180)

exchanger = HeatExchanger(hot, cold, 1000)

NTU = exchanger.calculate_NTU()
eff = exchanger.calculate_effectiveness()
Q = exchanger.calculate_heat()

Th_out, Tc_out = exchanger.calculate_outlet_temperatures()

Q_hot, Q_cold = exchanger.energy_balance()

print("\n===== HEAT EXCHANGER SIMULATION =====")

print(f"NTU: {NTU:.3f}")
print(f"Effectiveness: {eff:.3f}")
print(f"Heat transferred: {Q:.2f} W")

print(f"Hot outlet temperature: {Th_out:.2f} C")
print(f"Cold outlet temperature: {Tc_out:.2f} C")

print("\n===== ENERGY BALANCE =====")

print(f"Heat lost: {Q_hot:.2f} W")
print(f"Heat gained: {Q_cold:.2f} W")

print(f"Energy difference: {abs(Q_hot-Q_cold):.8f} W")

print("\n===== GRAPHS =====")

exchanger.plot_temperature_profile()
exchanger.plot_effectiveness_vs_NTU()
exchanger.plot_heat_vs_UA()
