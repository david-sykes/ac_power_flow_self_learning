"""Exercise 04 — Paper problems (impedance & admittance).

Work these with a calculator / by hand, then fill in the numeric answers
below. The tests recompute each answer from first principles and check
yours against it. Everything runs at f = 50 Hz, so ω = 2π·50 rad/s.

Fill in every `...` (they start as NaN / None so the tests fail until done).
Angles in radians, in (-π, π]. Peak-magnitude phasors throughout.

Run:
    uv run python -m pytest sections/04_impedance_admittance/exercises/04_paper_problems.py -v
"""

from __future__ import annotations

import cmath
import math

import numpy as np
import pytest

F = 50.0
OMEGA = 2 * math.pi * F

_TODO = float("nan")  # sentinel: replace with your answer


# Q1. A 10 mH inductor (L = 0.01 H) at 50 Hz.
#     What is its reactance X_L in ohms? (X_L = ωL, and it is positive.)
Q1_reactance_ohms: float = _TODO


# Q2. A 100 µF capacitor (C = 100e-6 F) at 50 Hz.
#     What is its reactance X_C in ohms? Remember it is NEGATIVE:
#     X_C = -1/(ωC).
Q2_reactance_ohms: float = _TODO


# Q3. A 10 Ω resistor in SERIES with the inductor from Q1.
#     The impedance is Z = 10 + jX_L. Give it in polar form:
#     its magnitude |Z| in ohms and its angle in radians.
Q3_magnitude_ohms: float = _TODO
Q3_angle_rad: float = _TODO


# Q4. A current I = 2∠0 A (peak) flows through the Q3 impedance.
#     Using V = Z·I, what are the peak voltage |V| and its phase (rad)?
#     And does the voltage LEAD or LAG the current? (Set the bool.)
Q4_voltage_peak: float = _TODO
Q4_voltage_phase_rad: float = _TODO
Q4_voltage_leads_current: bool | None = None  # True = leads, False = lags


# Q5. The admittance Y = 1/Z of the same Q3 impedance.
#     Give its conductance G and susceptance B in siemens.
#     (Careful: G ≠ 1/R and B ≠ 1/X — invert the whole complex number.)
Q5_conductance_S: float = _TODO
Q5_susceptance_S: float = _TODO


# Q6. Preview of section 05. The "power factor" of a load is cos(θ),
#     where θ is the impedance angle from Q3. Give the power factor, and
#     say whether it is LAGGING (inductive load, θ > 0) or leading.
Q6_power_factor: float = _TODO
Q6_is_lagging: bool | None = None  # True = lagging, False = leading


# ============================================================================
# TESTS
# ============================================================================

_XL = OMEGA * 0.01               # Q1 inductive reactance
_XC = -1.0 / (OMEGA * 100e-6)    # Q2 capacitive reactance
_Z3 = complex(10.0, _XL)         # Q3 series R-L impedance


def test_q1_inductor_reactance():
    assert math.isclose(Q1_reactance_ohms, _XL, rel_tol=1e-6)
    assert Q1_reactance_ohms > 0


def test_q2_capacitor_reactance():
    assert math.isclose(Q2_reactance_ohms, _XC, rel_tol=1e-6)
    assert Q2_reactance_ohms < 0


def test_q3_series_impedance_polar():
    assert math.isclose(Q3_magnitude_ohms, abs(_Z3), rel_tol=1e-6)
    assert math.isclose(Q3_angle_rad, cmath.phase(_Z3), rel_tol=1e-6)


def test_q4_ohms_law():
    V = _Z3 * complex(2.0, 0.0)
    assert math.isclose(Q4_voltage_peak, abs(V), rel_tol=1e-6)
    assert math.isclose(Q4_voltage_phase_rad, cmath.phase(V), rel_tol=1e-6)
    # Inductive impedance -> V leads I.
    assert Q4_voltage_leads_current is True


def test_q5_admittance_parts():
    Y = 1 / _Z3
    assert math.isclose(Q5_conductance_S, Y.real, rel_tol=1e-6)
    assert math.isclose(Q5_susceptance_S, Y.imag, rel_tol=1e-6)
    # Susceptance is negative for an inductive load.
    assert Q5_susceptance_S < 0


def test_q6_power_factor():
    assert math.isclose(Q6_power_factor, math.cos(cmath.phase(_Z3)), rel_tol=1e-6)
    # Positive impedance angle (inductive) -> lagging power factor.
    assert Q6_is_lagging is True


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
