"""Exercise 02 — Phasor Ohm's law and admittance.

Read concepts.md sections 6–7 before starting.

TASK
----
Ohm's law for phasors is V = Z·I, with Z complex. Everything here is one
complex multiply or divide — the physics is in what the complex arithmetic
does to the *angle*.

1. `voltage_across(Z, I)`  — given an impedance Z and a current phasor I,
   return the voltage phasor V = Z·I.
2. `current_through(Z, V)` — the inverse: I = V / Z.
3. `admittance(Z)`         — Y = 1/Z (siemens). NOTE: invert the whole
   complex number; do NOT invert R and X separately (concepts.md §7).
4. `conductance(Y)`        — G = Re{Y}.
5. `susceptance(Y)`        — B = Im{Y}.

Conventions:
- Phasors and Z, Y are Python `complex` values (peak-magnitude phasors).
- Passive sign convention: I points into the + terminal of V.

Run:
    uv run python -m pytest sections/04_impedance_admittance/exercises/02_ohms_law_admittance.py -v
"""

from __future__ import annotations

import cmath
import math

import numpy as np
import pytest


# ============================================================================
# YOUR IMPLEMENTATION
# ============================================================================

def voltage_across(Z: complex, I: complex) -> complex:
    """V = Z·I."""
    # TODO: implement
    ...


def current_through(Z: complex, V: complex) -> complex:
    """I = V / Z."""
    # TODO: implement
    ...


def admittance(Z: complex) -> complex:
    """Y = 1 / Z. Invert the whole complex number."""
    # TODO: implement
    ...


def conductance(Y: complex) -> float:
    """G = Re{Y}."""
    # TODO: implement
    ...


def susceptance(Y: complex) -> float:
    """B = Im{Y}."""
    # TODO: implement
    ...


# ============================================================================
# TESTS
# ============================================================================

F = 50.0
OMEGA = 2 * math.pi * F


def test_ohms_law_scales_and_rotates():
    # I = 2∠0 A through Z = 3 + 4j Ω  ->  V = (3+4j)(2) = 6 + 8j.
    V = voltage_across(Z=complex(3, 4), I=complex(2, 0))
    assert np.isclose(V, complex(6, 8))
    # Magnitude scaled by |Z|=5, angle rotated by atan2(4,3).
    assert np.isclose(abs(V), 10.0)
    assert np.isclose(cmath.phase(V), math.atan2(4, 3))


def test_current_through_inverts_ohms_law():
    Z = complex(3, 4)
    I = complex(2, 0)
    V = voltage_across(Z, I)
    assert np.isclose(current_through(Z, V), I)


def test_resistor_keeps_voltage_and_current_in_phase():
    # Purely real Z: V and I share a phase.
    I = 4 * cmath.exp(1j * 0.6)
    V = voltage_across(Z=complex(10, 0), I=I)
    assert np.isclose(cmath.phase(V), cmath.phase(I))
    assert np.isclose(abs(V), 40.0)


def test_inductor_makes_voltage_lead_current_by_90():
    # I along the real axis; V should be rotated +90° (leads).
    Z = 1j * OMEGA * 0.05  # jωL
    I = complex(1, 0)
    V = voltage_across(Z, I)
    lead = cmath.phase(V) - cmath.phase(I)
    assert np.isclose(lead, math.pi / 2)


def test_capacitor_makes_voltage_lag_current_by_90():
    Z = 1 / (1j * OMEGA * 100e-6)  # 1/(jωC)
    I = complex(1, 0)
    V = voltage_across(Z, I)
    lag = cmath.phase(V) - cmath.phase(I)
    assert np.isclose(lag, -math.pi / 2)


def test_admittance_is_reciprocal_of_impedance():
    Z = complex(3, 4)
    Y = admittance(Z)
    assert np.isclose(Y * Z, 1.0)


def test_admittance_of_resistor():
    # Pure resistor: G = 1/R, B = 0.
    Y = admittance(complex(20, 0))
    assert np.isclose(conductance(Y), 1 / 20)
    assert np.isclose(susceptance(Y), 0.0, atol=1e-12)


def test_admittance_mixes_real_and_imag_parts():
    # THE trap (concepts.md §7): for Z = 3 + 4j, G is NOT 1/3 and B is NOT 1/4.
    # Y = (3 - 4j)/25 = 0.12 - 0.16j.
    Y = admittance(complex(3, 4))
    assert np.isclose(conductance(Y), 3 / 25)
    assert np.isclose(susceptance(Y), -4 / 25)
    # Sanity: G is not 1/R and B is not 1/X.
    assert not np.isclose(conductance(Y), 1 / 3)


def test_susceptance_sign_flips_relative_to_reactance():
    # Inductor (X>0) has B<0; capacitor (X<0) has B>0.
    Y_L = admittance(1j * OMEGA * 0.01)
    Y_C = admittance(1 / (1j * OMEGA * 1e-4))
    assert susceptance(Y_L) < 0
    assert susceptance(Y_C) > 0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
