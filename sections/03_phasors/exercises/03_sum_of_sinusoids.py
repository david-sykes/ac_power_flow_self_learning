"""Exercise 03 — Sum of same-frequency sinusoids via phasors.

Read concepts.md section 5 before starting. This is the exercise that
demonstrates *why* phasors exist.

TASK
----
Implement `sum_sinusoids(components)` where `components` is a list of
`(amplitude, phase)` pairs describing sinusoids at a common (unspecified)
angular frequency:

    v(t) = Σ_k  A_k * cos(ω t + φ_k)

Return a single `(amplitude, phase)` pair (V_m, φ) such that

    v(t) = V_m * cos(ω t + φ)

The algorithm is one-liner-with-help:
    1. Build each phasor A_k * e^{jφ_k}.
    2. Sum them as ordinary complex numbers.
    3. Read off the magnitude and angle.

Reuse the helpers you wrote in exercises 01–02 if you like; you can
also do it inline with `cmath`.

The test suite cross-checks the phasor result against the numerical
sum of the same sinusoids in the time domain. They must agree, because
phasor sum *is* the time-domain sum (§5).

Run:
    uv run python -m pytest sections/03_phasors/exercises/03_sum_of_sinusoids.py -v
"""

from __future__ import annotations

import cmath
import math
from typing import Iterable

import numpy as np
import pytest


# ============================================================================
# YOUR IMPLEMENTATION
# ============================================================================

def polar_to_rect(magnitude: float, angle: float) -> complex:
    """Return magnitude * e^{j * angle} as a complex number."""
    return magnitude * cmath.exp(1j*angle)


def rect_to_polar(z: complex) -> tuple[float, float]:
    """Return (magnitude, angle_radians) for z, with angle in (-π, π]."""
    # TODO: implement
    magnitude = math.sqrt(z.imag**2 + z.real**2)
    angle = math.atan2(z.imag, z.real)
    return magnitude, angle

def add_polar(
    m1: float, a1: float, m2: float, a2: float
) -> tuple[float, float]:
    """Add two phasors given in polar form, return the sum in polar form."""
    # TODO: implement
    c1 = polar_to_rect(m1, a1)
    c2 = polar_to_rect(m2, a2)
    c3 = c1 + c2
    return rect_to_polar(c3)



def sum_sinusoids(
    components: Iterable[tuple[float, float]],
) -> tuple[float, float]:
    """Return (V_m, φ) for the sum of all (amplitude, phase) sinusoids.

    All components share an (unspecified) angular frequency ω.
    """
    # TODO: implement
    if len(components) > 0:
        initial_magnitude, initial_angle = components[0]
        initial_rect = polar_to_rect(initial_magnitude, initial_angle)
        for magnitude, angle in components[1:]:
            c_rect = polar_to_rect(magnitude, angle)
            initial_rect += c_rect
        out_magnitude, out_angle = rect_to_polar(initial_rect)
        return out_magnitude, out_angle
    else:
        return 0,0


# ============================================================================
# TESTS
# ============================================================================

def _time_domain_sum(components, omega, t):
    """Reference: sum the sinusoids in the time domain, sample by sample."""
    total = np.zeros_like(t)
    for amp, phi in components:
        total = total + amp * np.cos(omega * t + phi)
    return total


def _peak_and_phase_from_samples(samples, omega, t):
    """Recover (V_m, φ) from a sampled sinusoid by fitting cos & sin amplitudes.

    Uses the fact that a single-frequency signal v(t) = a cos(ωt) + b sin(ωt)
    has amplitude √(a²+b²) and phase atan2(-b, a). Computed by projecting
    onto cos(ωt) and sin(ωt) over an integer number of periods.
    """
    a = 2 * np.mean(samples * np.cos(omega * t))
    b = 2 * np.mean(samples * np.sin(omega * t))
    V_m = math.sqrt(a * a + b * b)
    phi = math.atan2(-b, a)
    return V_m, phi


def _assert_phasor_matches_time_domain(components):
    """Cross-check the phasor sum against a numerical fit of the time-domain sum."""
    omega = 2 * math.pi * 50.0
    T = 2 * math.pi / omega
    t = np.linspace(0, 8 * T, 8 * 2000, endpoint=False)  # 8 full periods
    samples = _time_domain_sum(components, omega, t)
    expected_Vm, expected_phi = _peak_and_phase_from_samples(samples, omega, t)
    got_Vm, got_phi = sum_sinusoids(components)
    assert np.isclose(got_Vm, expected_Vm, atol=1e-3)
    # Phases compared via wrap-aware difference.
    phi_diff = math.atan2(math.sin(got_phi - expected_phi), math.cos(got_phi - expected_phi))
    assert np.isclose(phi_diff, 0.0, atol=1e-3)


def test_single_component_passthrough():
    Vm, phi = sum_sinusoids([(3.0, 0.7)])
    assert np.isclose(Vm, 3.0)
    assert np.isclose(phi, 0.7)


def test_two_in_phase_components_add_amplitudes():
    Vm, phi = sum_sinusoids([(2.0, 0.4), (5.0, 0.4)])
    assert np.isclose(Vm, 7.0)
    assert np.isclose(phi, 0.4)


def test_two_antiphase_components_cancel():
    Vm, _ = sum_sinusoids([(4.0, 1.1), (4.0, 1.1 + math.pi)])
    assert np.isclose(Vm, 0.0, atol=1e-12)


def test_worked_example_3_plus_4j():
    # Worked example from concepts.md §5:
    # 3 cos(ωt) + 4 cos(ωt + π/2)  →  5 cos(ωt + atan2(4,3)).
    Vm, phi = sum_sinusoids([(3.0, 0.0), (4.0, math.pi / 2)])
    assert np.isclose(Vm, 5.0)
    assert np.isclose(phi, math.atan2(4, 3))


def test_matches_time_domain_two_components():
    _assert_phasor_matches_time_domain([(2.5, 0.3), (1.7, -0.8)])


def test_matches_time_domain_three_components():
    _assert_phasor_matches_time_domain(
        [(1.0, 0.0), (2.0, math.pi / 3), (1.5, -math.pi / 4)]
    )


def test_matches_time_domain_many_components():
    rng = np.random.default_rng(0)
    components = [(float(rng.uniform(0.5, 5.0)), float(rng.uniform(-math.pi, math.pi)))
                  for _ in range(8)]
    _assert_phasor_matches_time_domain(components)


def test_empty_input_returns_zero():
    Vm, _ = sum_sinusoids([])
    assert np.isclose(Vm, 0.0)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
