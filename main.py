import matplotlib.pyplot as plt
import math

class Fluid:
    def __init__(self, name, temperature, mass_flow, cp):
        self.name = name
        self.temperature = temperature
        self.mass_flow = mass_flow
        self.cp = cp

    def heat_capacity_rate(self):
        return self.mass_flow * self.cp


class HeatExchanger:
    def __init__(self, hot_fluid, cold_fluid, UA):
        self.hot = hot_fluid
        self.cold = cold_fluid
        self.UA = UA

    def calculate_NTU(self):
        Ch = self.hot.heat_capacity_rate()
        Cc = self.cold.heat_capacity_rate()
        return self.UA / min(Ch, Cc)

    def calculate_effectiveness(self):
        Ch = self.hot.heat_capacity_rate()
        Cc = self.cold.heat_capacity_rate()

        Cmin = min(Ch, Cc)
        Cmax = max(Ch, Cc)
        Cr = Cmin / Cmax
        NTU = self.calculate_NTU()

        if abs(Cr - 1) < 1e-9:
            return NTU / (1 + NTU)

        return (1 - math.exp(-NTU * (1 - Cr))) / (
            1 - Cr * math.exp(-NTU * (1 - Cr))
        )

    def calculate_heat(self):
        Ch = self.hot.heat_capacity_rate()
        Cc = self.cold.heat_capacity_rate()

        Cmin = min(Ch, Cc)
        delta_T = self.hot.temperature - self.cold.temperature

        Qmax = Cmin * delta_T
        return self.calculate_effectiveness() * Qmax

    def calculate_outlet_temperatures(self):
        Q = self.calculate_heat()
        Ch = self.hot.heat_capacity_rate()
        Cc = self.cold.heat_capacity_rate()

        Th_out = self.hot.temperature - Q / Ch
        Tc_out = self.cold.temperature + Q / Cc

        return Th_out, Tc_out


hot = Fluid("Hot fluid", 80, 0.2, 4180)
cold = Fluid("Cold fluid", 20, 0.3, 4180)

exchanger = HeatExchanger(hot, cold, 1000)

Q = exchanger.calculate_heat()
NTU = exchanger.calculate_NTU()
eff = exchanger.calculate_effectiveness()
Th_out, Tc_out = exchanger.calculate_outlet_temperatures()

print("HEAT EXCHANGER SIMULATION")
print("-------------------------")
print(f"NTU: {NTU:.3f}")
print(f"Effectiveness: {eff:.3f}")
print(f"Heat transferred: {Q:.2f} W")
print(f"Hot outlet temperature: {Th_out:.2f} C")
print(f"Cold outlet temperature: {Tc_out:.2f} C")
print(f"Cold outlet temperature: {Tc_out:.2f} C")

# Temperature Distribution Graph

x = [0, 1]

hot_temp = [hot.temperature, Th_out]
cold_temp = [Tc_out, cold.temperature]

plt.figure(figsize=(8, 5))

plt.plot(x, hot_temp, 'r-o', label='Hot Fluid')
plt.plot(x, cold_temp, 'b-o', label='Cold Fluid')

plt.xlabel("Heat Exchanger Length")
plt.ylabel("Temperature (°C)")
plt.title("Counter-Flow Heat Exchanger")
plt.legend()
plt.grid(True)

plt.savefig("temperature_distribution.png")

plt.show()

# GRAPH 2: Effectiveness vs NTU

Ch = hot.heat_capacity_rate()
Cc = cold.heat_capacity_rate()

Cmin = min(Ch, Cc)
Cmax = max(Ch, Cc)

Cr = Cmin / Cmax

ntu_values = [i * 0.05 for i in range(1, 101)]
effectiveness_values = []

for n in ntu_values:

    if abs(Cr - 1) < 1e-9:
        epsilon = n / (1 + n)
    else:
        epsilon = (
            1 - math.exp(-n * (1 - Cr))
        ) / (
            1 - Cr * math.exp(-n * (1 - Cr))
        )

    effectiveness_values.append(epsilon)

plt.figure(figsize=(8, 5))

plt.plot(
    ntu_values,
    effectiveness_values,
    'g-',
    label='Effectiveness'
)

plt.scatter(
    [NTU],
    [eff],
    color='red',
    label='Operating Point'
)

plt.xlabel('NTU')
plt.ylabel('Effectiveness')
plt.title('Effectiveness vs NTU')
plt.legend()
plt.grid(True)

plt.savefig("effectiveness_ntu.png")
plt.show()

print("Second graph generated successfully!")
