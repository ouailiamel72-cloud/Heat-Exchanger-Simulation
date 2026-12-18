
# Heat Exchanger Simulation

## 1. Introduction

This project presents a numerical simulation of a counter-flow heat exchanger using Python and Object-Oriented Programming (OOP).

A heat exchanger is a physical system that transfers thermal energy between two fluids at different temperatures without mixing them.

## 2. Objectives

- Calculate the heat transfer rate.
- Determine the outlet temperatures of both fluids.
- Calculate the Number of Transfer Units (NTU).
- Calculate the heat exchanger effectiveness.
- Apply Object-Oriented Programming concepts.

## 3. Physical Model

The simulation is based on the Effectiveness-NTU method for a counter-flow heat exchanger.

### Main equations

Heat capacity rate:

C = m_dot * Cp

Number of Transfer Units:

NTU = UA / Cmin

Heat transfer rate:

Q = epsilon * Qmax

Maximum heat transfer:

Qmax = Cmin * (Th,in - Tc,in)

## 4. Initial Parameters

| Parameter | Hot Fluid | Cold Fluid |
|---|---:|---:|
| Inlet temperature | 80 °C | 20 °C |
| Mass flow rate | 0.2 kg/s | 0.3 kg/s |
| Specific heat | 4180 J/kg.K | 4180 J/kg.K |

Overall heat transfer conductance:

UA = 1000 W/K

## 5. Object-Oriented Programming

The program contains two main classes:

- Fluid: Represents the hot and cold fluids.
- HeatExchanger: Models the heat exchanger and performs thermal calculations.

## 6. Results

The program calculates:

- NTU
- Heat exchanger effectiveness
- Heat transfer rate
- Hot fluid outlet temperature
- Cold fluid outlet temperature

## 7. Assumptions

- Steady-state operation.
- No heat losses to the surroundings.
- Constant specific heat capacity.
- Counter-flow configuration.

## 8. Technologies

- Python 3
- Math library
- Object-Oriented Programming

## 9. Author

L3 Physics - Energy Speciality
