"""Interactive Streamlit dashboard for the heat exchanger project."""
import numpy as np
import matplotlib.pyplot as plt
import streamlit as st
from main import Fluid, HeatExchanger

st.set_page_config(page_title="Heat Exchanger Simulator", page_icon="🌡️", layout="wide")
st.title("🌡️ Heat Exchanger Simulation")
st.caption("Interactive thermal analysis using the Effectiveness–NTU method and Object-Oriented Programming.")

with st.sidebar:
    st.header("Operating parameters")
    th = st.number_input("Hot-fluid inlet temperature (°C)", min_value=-50.0, max_value=500.0, value=80.0, step=1.0)
    tc = st.number_input("Cold-fluid inlet temperature (°C)", min_value=-50.0, max_value=500.0, value=20.0, step=1.0)
    mh = st.number_input("Hot-fluid mass flow rate (kg/s)", min_value=0.001, max_value=100.0, value=0.2, step=0.01, format="%.3f")
    mc = st.number_input("Cold-fluid mass flow rate (kg/s)", min_value=0.001, max_value=100.0, value=0.3, step=0.01, format="%.3f")
    cph = st.number_input("Hot-fluid specific heat (J/kg·K)", min_value=1.0, max_value=10000.0, value=4180.0, step=10.0)
    cpc = st.number_input("Cold-fluid specific heat (J/kg·K)", min_value=1.0, max_value=10000.0, value=4180.0, step=10.0)
    ua = st.number_input("Overall conductance UA (W/K)", min_value=1.0, max_value=1000000.0, value=1000.0, step=50.0)
    arrangement_label = st.selectbox("Flow arrangement", ["Counter-flow", "Parallel-flow"])
    arrangement = "counter" if arrangement_label == "Counter-flow" else "parallel"

if th <= tc:
    st.error("The hot-fluid inlet temperature must be higher than the cold-fluid inlet temperature.")
    st.stop()

hot = Fluid("Hot fluid", th, mh, cph)
cold = Fluid("Cold fluid", tc, mc, cpc)
hx = HeatExchanger(hot, cold, ua, arrangement)
r = hx.results()

st.subheader("Calculated performance")
a, b, c, d = st.columns(4)
a.metric("Heat transfer rate", f"{r['Q_W']:,.1f} W")
b.metric("Effectiveness", f"{r['effectiveness']:.4f}")
c.metric("NTU", f"{r['NTU']:.4f}")
d.metric("Capacity ratio", f"{r['capacity_ratio']:.4f}")

e, f = st.columns(2)
e.metric("Hot-fluid outlet temperature", f"{r['hot_outlet_C']:.2f} °C")
f.metric("Cold-fluid outlet temperature", f"{r['cold_outlet_C']:.2f} °C")

st.divider()
left, right = st.columns(2)

with left:
    st.subheader("Graph 1 — Effectiveness versus NTU")
    ntu_values = np.linspace(0.01, 5.0, 250)
    eff_values = []
    for n in ntu_values:
        temp_hx = HeatExchanger(hot, cold, n * hx.Cmin, arrangement)
        eff_values.append(temp_hx.effectiveness)
    fig, ax = plt.subplots()
    ax.plot(ntu_values, eff_values, label=arrangement_label)
    ax.scatter([hx.NTU], [hx.effectiveness], label="Current operating point")
    ax.set_xlabel("NTU")
    ax.set_ylabel("Effectiveness (ε)")
    ax.set_title("Heat exchanger effectiveness")
    ax.grid(True)
    ax.legend()
    st.pyplot(fig)
    plt.close(fig)

with right:
    st.subheader("Graph 2 — Heat transfer versus UA")
    ua_values = np.linspace(max(1.0, ua * 0.05), ua * 2.0, 200)
    q_values = []
    for u in ua_values:
        temp_hx = HeatExchanger(hot, cold, u, arrangement)
        q_values.append(temp_hx.heat_transfer_rate)
    fig2, ax2 = plt.subplots()
    ax2.plot(ua_values, q_values)
    ax2.scatter([ua], [hx.heat_transfer_rate], label="Current operating point")
    ax2.set_xlabel("UA (W/K)")
    ax2.set_ylabel("Heat transfer rate Q (W)")
    ax2.set_title("Thermal performance versus conductance")
    ax2.grid(True)
    ax2.legend()
    st.pyplot(fig2)
    plt.close(fig2)

st.divider()
st.subheader("Comparison of flow arrangements")
counter = HeatExchanger(hot, cold, ua, "counter").results()
parallel = HeatExchanger(hot, cold, ua, "parallel").results()
comparison = {
    "Parameter": ["Effectiveness", "Heat transfer rate (W)", "Hot outlet (°C)", "Cold outlet (°C)"],
    "Counter-flow": [counter["effectiveness"], counter["Q_W"], counter["hot_outlet_C"], counter["cold_outlet_C"]],
    "Parallel-flow": [parallel["effectiveness"], parallel["Q_W"], parallel["hot_outlet_C"], parallel["cold_outlet_C"]],
}
st.dataframe(comparison, use_container_width=True)

st.info("Model assumptions: steady-state operation, negligible heat loss to surroundings, constant specific heat capacities, and a constant overall conductance UA.")
st.caption("Academic project — L3 Physics, Energy Speciality.")
