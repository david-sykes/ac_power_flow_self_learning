"""Exercise 01 — Impedance of R, L, C.

Read concepts.md sections 1–5 before starting.

TASK
----
Turn each ideal component into a single complex impedance, then read the
resistance / reactance / magnitude / angle back off it.

1. `z_resistor(R)`             — return Z_R = R (a real complex number).
2. `z_inductor(L, omega)`      — return Z_L = jωL.
3. `z_capacitor(C, omega)`     — return Z_C = 1/(jωC).  (Equals -j/(ωC).)

Then the readers, which work on ANY impedance Z = R + jX:

4. `resistance(Z)`             — Re{Z}.
5. `reactance(Z)`             — Im{Z}  (SIGNED: + for inductive, - for capacitive).
6. `impedance_magnitude(Z)`    — |Z| = sqrt(R² + X²).
7. `impedance_angle(Z)`        — angle of Z in radians, in (-π, π].
                                 This is the phase by which V leads I. Use
                                 cmath.phase / np.angle, NOT arctan(X/R).

Conventions (peak-magnitude phasors, concepts.md §1):
- R in ohms, L in henries, C in farads, omega in rad/s.
- Impedances are Python `complex` values, in ohms.

Run:
    uv run python -m pytest sections/04_impedance_admittance/exercises/01_component_impedance.py -v
"""

from __future__ import annotations

import cmath
import math

import numpy as np
import pytest


# ============================================================================
# YOUR IMPLEMENTATION
# ============================================================================

def z_resistor(R: float) -> complex:
    """Impedance of a resistor: Z_R = R (purely real)."""
    # TODO: implement
    return R + 0j


def z_inductor(L: float, omega: float) -> complex:
    """Impedance of an inductor: Z_L = jωL (purely imaginary, positive)."""
    # TODO: implement
    return omega*L*1j


def z_capacitor(C: float, omega: float) -> complex:
    """Impedance of a capacitor: Z_C = 1/(jωC) (purely imaginary, negative)."""
    # TODO: implement
    return -1j/(omega*C)


def resistance(Z: complex) -> float:
    """Resistive part R = Re{Z}."""
    # TODO: implement
    return Z.real


def reactance(Z: complex) -> float:
    """Reactive part X = Im{Z} (signed)."""
    # TODO: implement
    return Z.imag


def impedance_magnitude(Z: complex) -> float:
    """|Z| = sqrt(R² + X²)."""
    # TODO: implement
    return abs(Z)


def impedance_angle(Z: complex) -> float:
    """Angle of Z in radians — the phase by which V leads I."""
    # TODO: implement
    _, phase = cmath.polar(Z)
    return phase


# ============================================================================
# TESTS
# ============================================================================

F = 50.0
OMEGA = 2 * math.pi * F


def test_resistor_is_purely_real():
    Z = z_resistor(10.0)
    assert np.isclose(Z.real, 10.0)
    assert np.isclose(Z.imag, 0.0, atol=1e-12)
    # Resistor angle is 0: voltage and current in phase.
    assert np.isclose(impedance_angle(Z), 0.0)


def test_resistor_is_frequency_independent():
    # Same R at two different frequencies -> identical impedance.
    assert z_resistor(47.0) == z_resistor(47.0)
    assert np.isclose(impedance_magnitude(z_resistor(47.0)), 47.0)


def test_inductor_is_positive_imaginary():
    # 10 mH at 50 Hz: X_L = ωL = 2π·50·0.01 ≈ 3.1416 Ω.
    Z = z_inductor(L=0.01, omega=OMEGA)
    assert np.isclose(Z.real, 0.0, atol=1e-12)
    assert np.isclose(Z.imag, OMEGA * 0.01)
    assert Z.imag > 0


def test_inductor_voltage_leads_by_90_degrees():
    Z = z_inductor(L=0.05, omega=OMEGA)
    assert np.isclose(impedance_angle(Z), math.pi / 2)


def test_inductor_reactance_grows_with_frequency():
    # Doubling ω doubles the inductive reactance.
    x1 = reactance(z_inductor(L=0.02, omega=OMEGA))
    x2 = reactance(z_inductor(L=0.02, omega=2 * OMEGA))
    assert np.isclose(x2, 2 * x1)


def test_capacitor_is_negative_imaginary():
    # 100 µF at 50 Hz: X_C = -1/(ωC) = -1/(2π·50·100e-6) ≈ -31.83 Ω.
    Z = z_capacitor(C=100e-6, omega=OMEGA)
    assert np.isclose(Z.real, 0.0, atol=1e-12)
    assert np.isclose(Z.imag, -1.0 / (OMEGA * 100e-6))
    assert Z.imag < 0


def test_capacitor_voltage_lags_by_90_degrees():
    Z = z_capacitor(C=100e-6, omega=OMEGA)
    assert np.isclose(impedance_angle(Z), -math.pi / 2)


def test_capacitor_reactance_shrinks_with_frequency():
    # Doubling ω halves the magnitude of capacitive reactance.
    x1 = reactance(z_capacitor(C=1e-6, omega=OMEGA))
    x2 = reactance(z_capacitor(C=1e-6, omega=2 * OMEGA))
    assert np.isclose(x2, x1 / 2)


def test_reactance_is_signed():
    # Inductive reactance positive, capacitive reactance negative.
    assert reactance(z_inductor(L=0.01, omega=OMEGA)) > 0
    assert reactance(z_capacitor(C=1e-4, omega=OMEGA)) < 0


def test_magnitude_and_angle_of_mixed_impedance():
    # A series R-L would give Z = 3 + 4j (built by hand here).
    Z = complex(3.0, 4.0)
    assert np.isclose(resistance(Z), 3.0)
    assert np.isclose(reactance(Z), 4.0)
    assert np.isclose(impedance_magnitude(Z), 5.0)
    assert np.isclose(impedance_angle(Z), math.atan2(4, 3))


def test_angle_uses_atan2_not_ratio():
    # Z in the fourth quadrant (R>0, X<0): angle must be negative, not
    # collapsed by arctan(X/R). A capacitive branch with equal R and |X|.
    Z = complex(2.0, -2.0)
    assert np.isclose(impedance_angle(Z), -math.pi / 4)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
