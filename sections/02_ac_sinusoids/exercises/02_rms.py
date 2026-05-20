"""Exercise 02 — RMS, two ways.

Read concepts.md sections 4–6 before starting.

TASK
----
Implement RMS twice, then convince yourself they agree.

1. `rms_numerical(samples)` — given an array of evenly-spaced samples covering
   an integer number of full periods, compute

        sqrt( mean( samples**2 ) )

   directly from the definition. No knowledge of the signal's shape required.

2. `rms_sinusoid(amplitude)` — return the *analytical* RMS of a pure cosine
   of the given peak amplitude. From concepts.md §4 this is just V_m / sqrt(2).

3. `rms_sinusoid_with_dc(amplitude, dc_offset)` — analytical RMS of
   v(t) = V_dc + V_m cos(ω t + φ). From concepts.md §5 this is
   sqrt(V_dc^2 + V_m^2 / 2). The cross term integrates to zero (DC and a
   pure cosine are orthogonal), which is why the answer doesn't depend on φ
   and why the components combine in quadrature rather than linearly.

The tests cross-check the analytical formulas against the numerical
computation on synthetic signals.

Run:
    uv run python -m pytest sections/02_ac_sinusoids/exercises/02_rms.py -v
"""

from __future__ import annotations

import numpy as np
import pytest
import math


# ============================================================================
# YOUR IMPLEMENTATION
# ============================================================================

def rms_numerical(samples: np.ndarray) -> float:
    """sqrt(mean(samples**2)) — straight from the RMS definition."""
    # TODO: implement
    return np.sqrt(np.mean(samples**2))


def rms_sinusoid(amplitude: float) -> float:
    """Analytical RMS of V_m * cos(ω t + φ) — independent of ω and φ."""
    # TODO: implement
    return amplitude / math.sqrt(2) 


def rms_sinusoid_with_dc(amplitude: float, dc_offset: float) -> float:
    """Analytical RMS of V_dc + V_m * cos(ω t + φ)."""
    # DC and a pure cosine are orthogonal — their RMS contributions combine
    # in quadrature, not linearly. See concepts.md §5.
    return math.sqrt(dc_offset**2 + rms_sinusoid(amplitude)**2)


# ============================================================================
# TESTS
# ============================================================================

def _cosine_samples(amplitude, frequency, phase, n_periods=10, samples_per_period=1000):
    """Helper: generate samples of a pure cosine over an integer number of periods."""
    T = 1 / frequency
    t = np.linspace(0, n_periods * T, n_periods * samples_per_period, endpoint=False)
    return amplitude * np.cos(2 * np.pi * frequency * t + phase)


def test_rms_numerical_of_dc():
    # An array of constant values c has RMS = |c|.
    samples = np.full(1000, 7.0)
    assert np.isclose(rms_numerical(samples), 7.0)


def test_rms_sinusoid_formula():
    # 230 V mains: V_m = 230 * sqrt(2) ≈ 325.27, RMS should be 230.
    assert np.isclose(rms_sinusoid(230 * np.sqrt(2)), 230.0)
    assert np.isclose(rms_sinusoid(1.0), 1 / np.sqrt(2))
    assert np.isclose(rms_sinusoid(10.0), 10 / np.sqrt(2))


def test_numerical_matches_analytical_for_pure_cosine():
    # The whole point: numerical RMS over an integer number of periods should
    # agree with V_m / sqrt(2) to high precision.
    samples = _cosine_samples(amplitude=5.0, frequency=50.0, phase=0.7)
    assert np.isclose(rms_numerical(samples), rms_sinusoid(5.0), atol=1e-6)


def test_rms_independent_of_phase():
    # Phase shifting a sinusoid mustn't change its RMS.
    s1 = _cosine_samples(amplitude=1.0, frequency=50.0, phase=0.0)
    s2 = _cosine_samples(amplitude=1.0, frequency=50.0, phase=1.234)
    assert np.isclose(rms_numerical(s1), rms_numerical(s2), atol=1e-6)


def test_rms_with_dc_offset_formula():
    # Pure DC: V_m = 0, so RMS = |V_dc|.
    assert np.isclose(rms_sinusoid_with_dc(0.0, 12.0), 12.0)
    # Pure AC: V_dc = 0, so the function should reduce to V_m / sqrt(2).
    assert np.isclose(rms_sinusoid_with_dc(10.0, 0.0), 10 / np.sqrt(2))


def test_numerical_matches_analytical_with_dc_offset():
    V_dc, V_m, f = 3.0, 4.0, 50.0
    samples = V_dc + _cosine_samples(amplitude=V_m, frequency=f, phase=0.0)
    expected = rms_sinusoid_with_dc(V_m, V_dc)
    # 3 + 4cos(...) should give sqrt(9 + 8) = sqrt(17) ≈ 4.123.
    assert np.isclose(expected, np.sqrt(17.0))
    assert np.isclose(rms_numerical(samples), expected, atol=1e-6)


def test_uk_mains_peak_to_rms():
    # The peak of UK mains is V_m = 230 * sqrt(2) ≈ 325.27 V.
    V_m = 230 * np.sqrt(2)
    samples = _cosine_samples(amplitude=V_m, frequency=50.0, phase=0.0)
    assert np.isclose(rms_numerical(samples), 230.0, atol=1e-4)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
