# Heat Exchanger Simulation

An Object-Oriented Python project for thermal analysis of heat exchangers using the **Effectiveness–NTU method**.

## Features

- Calculates heat-capacity rates, NTU, capacity ratio and effectiveness.
- Predicts heat-transfer rate and both outlet temperatures.
- Supports **counter-flow** and **parallel-flow** configurations.
- Interactive Streamlit dashboard with adjustable physical parameters.
- Two plots: effectiveness versus NTU, and heat-transfer rate versus UA.
- Side-by-side comparison of both flow arrangements.

## Project structure

```text
Heat-Exchanger-Simulation/
├── main.py              # OOP physical model and command-line example
├── app.py               # Interactive Streamlit dashboard and graphs
├── requirements.txt     # Required Python packages
├── test_simulation.py   # Basic model tests
└── README.md            # Project documentation
```

## Physical model

Heat-capacity rate:

\[
C = \dot{m} c_p
\]

Minimum and maximum heat-capacity rates:

\[
C_{\min}=\min(C_h,C_c), \qquad C_{\max}=\max(C_h,C_c)
\]

Number of Transfer Units:

\[
NTU = \frac{UA}{C_{\min}}
\]

Capacity ratio:

\[
C_r=\frac{C_{\min}}{C_{\max}}
\]

Maximum heat-transfer rate:

\[
Q_{\max}=C_{\min}(T_{h,in}-T_{c,in})
\]

Actual heat-transfer rate:

\[
Q=\varepsilon Q_{\max}
\]

For counter-flow:

\[
\varepsilon =
\frac{1-\exp[-NTU(1-C_r)]}
{1-C_r\exp[-NTU(1-C_r)]}
\]

For the special case \(C_r=1\), counter-flow effectiveness is:

\[
\varepsilon=\frac{NTU}{1+NTU}
\]

For parallel-flow:

\[
\varepsilon =
\frac{1-\exp[-NTU(1+C_r)]}{1+C_r}
\]

Outlet temperatures:

\[
T_{h,out}=T_{h,in}-\frac{Q}{C_h}
\]

\[
T_{c,out}=T_{c,in}+\frac{Q}{C_c}
\]

## Run the project

Install Python 3, then install the dependencies:

```bash
pip install -r requirements.txt
```

Run the numerical example:

```bash
python main.py
```

Launch the interactive dashboard:

```bash
streamlit run app.py
```

The dashboard lets the user change inlet temperatures, mass flow rates, specific heat capacities, UA and flow arrangement. The results and graphs update automatically.

## Run tests

```bash
python -m unittest test_simulation.py
```

## Model assumptions

- Steady-state operation.
- No heat losses to the surroundings.
- Constant specific heat capacity for each fluid.
- Constant overall heat-transfer conductance \(UA\).
- Both fluids remain in their intended hot/cold roles.

## Author

L3 Physics — Energy Speciality
