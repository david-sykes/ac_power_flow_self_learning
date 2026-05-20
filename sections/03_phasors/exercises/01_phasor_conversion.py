"""Exercise 01 — Time domain ↔ phasor conversion.

Read concepts.md sections 2–3 before starting.

TASK
----
Implement the two-way street between a sinusoid and its phasor.

1. `to_phasor(amplitude, phase)` — given the peak amplitude V_m and phase φ
   of v(t) = V_m * cos(ω t + φ), return the complex phasor V_m * e^{jφ}.
   The frequency does NOT appear; phasors live in a single-frequency world
   and ω is carried separately.

2. `from_phasor(phasor, omega, t)` — given a complex phasor V, the angular
   frequency ω, and an array of sample times t, return
        v(t) = Re{ V * e^{jωt} }
   as a real-valued numpy array. This is the inverse of `to_phasor`.

3. `peak(phasor)` and `phase(phasor)` — read the peak amplitude V_m and the
   phase φ off a phasor. These are just |V| and atan2(Im V, Re V).
   Use cmath.phase or np.angle — NOT arctan(Im/Re) — to preserve quadrant.

Conventions (matching concepts.md §3, peak-magnitude phasor):
- `amplitude` is the peak V_m (NOT RMS).
- `phase` is in radians.
- `omega` is in rad/s.
- Phasors are Python `complex` (or numpy complex) values.

Run:
    uv run python -m pytest sections/03_phasors/exercises/01_phasor_conversion.py -v
"""

from __future__ import annotations

import cmath
import math

import numpy as np
import pytest


# ============================================================================
# YOUR IMPLEMENTATION
# ============================================================================

def to_phasor(amplitude: float, phase: float) -> complex:
    """Return V_m * e^{jφ} as a complex number."""
    # TODO: implement
    return amplitude * cmath.exp(1j * phase)


def from_phasor(phasor: complex, omega: float, t: np.ndarray) -> np.ndarray:
    """Return Re{ phasor * e^{jωt} } evaluated at every t."""
    # TODO: implement
    return (phasor * np.exp(1j * omega * t)).real


def peak(phasor: complex) -> float:
    """Return the peak amplitude V_m = |phasor|."""
    # TODO: implement
    return abs(phasor)


def phase(phasor: complex) -> float:
    """Return the phase angle φ in radians, in (-π, π]."""
    # TODO: implement
    # return cmath.phase(phasor)
    return math.atan2(phasor.imag, phasor.real)

# ============================================================================
# TESTS
# ============================================================================

def test_to_phasor_pure_cosine():
    # v(t) = 10 cos(ω t) → V = 10 + 0j.
    V = to_phasor(amplitude=10.0, phase=0.0)
    assert np.isclose(V.real, 10.0)
    assert np.isclose(V.imag, 0.0, atol=1e-12)


def test_to_phasor_quarter_lead():
    # v(t) = 1 cos(ω t + π/2) = -sin(ω t) → V = 0 + 1j.
    V = to_phasor(amplitude=1.0, phase=math.pi / 2)
    assert np.isclose(V.real, 0.0, atol=1e-12)
    assert np.isclose(V.imag, 1.0)


def test_to_phasor_negative_phase():
    # v(t) = 2 cos(ω t - π/3) → V = 2 e^{-jπ/3}.
    V = to_phasor(amplitude=2.0, phase=-math.pi / 3)
    expected = 2 * cmath.exp(-1j * math.pi / 3)
    assert np.isclose(V, expected)


def test_peak_and_phase_readers():
    V = to_phasor(amplitude=5.0, phase=0.7)
    assert np.isclose(peak(V), 5.0)
    assert np.isclose(phase(V), 0.7)


def test_phase_uses_atan2_quadrants():
    # A phasor with negative real AND negative imag part sits in the third
    # quadrant — phase should be in (-π, -π/2), NOT atan(b/a) ≈ +ve.
    V = complex(-1.0, -1.0)
    assert np.isclose(phase(V), -3 * math.pi / 4)


def test_from_phasor_at_t_zero():
    # v(0) = Re{V * e^{j0}} = Re{V}.
    V = complex(3.0, 4.0)  # peak 5, phase atan2(4,3)
    v = from_phasor(V, omega=2 * math.pi * 50, t=np.array([0.0]))
    assert np.isclose(v[0], 3.0)


def test_from_phasor_reconstructs_cosine():
    # to_phasor then from_phasor should reproduce the original cosine.
    f = 50.0
    omega = 2 * math.pi * f
    amplitude = 7.0
    phi = 0.3
    V = to_phasor(amplitude, phi)
    t = np.linspace(0, 4 / f, 1000)
    v_phasor = from_phasor(V, omega, t)
    v_direct = amplitude * np.cos(omega * t + phi)
    assert np.allclose(v_phasor, v_direct)


def test_round_trip_recovers_peak_and_phase():
    # Phasor → time domain → peak/phase recovery.
    V_in = to_phasor(amplitude=12.0, phase=-0.9)
    omega = 2 * math.pi * 60
    t = np.linspace(0, 5 / 60, 5000)
    v = from_phasor(V_in, omega, t)
    # The peak of the reconstructed signal should match V_m to within sampling.
    assert np.isclose(np.max(np.abs(v)), 12.0, atol=1e-2)


def test_from_phasor_output_shape_and_dtype():
    V = to_phasor(1.0, 0.0)
    t = np.linspace(0, 0.02, 200)
    v = from_phasor(V, omega=2 * math.pi * 50, t=t)
    assert v.shape == t.shape
    # The output should be real-valued, not complex. We've taken Re{}.
    assert np.isrealobj(v) or np.allclose(v.imag, 0)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
