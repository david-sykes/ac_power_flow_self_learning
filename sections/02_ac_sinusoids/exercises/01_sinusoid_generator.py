"""Exercise 01 — Generate a sinusoid.

Read concepts.md sections 1–2 before starting.

TASK
----
Implement `sinusoid(amplitude, frequency, phase, t)` returning the array

    v(t) = amplitude * cos(2*pi*frequency*t + phase)

at every sample in `t`.

Conventions (matching concepts.md §2):
- `amplitude` is the **peak** $V_m$, not RMS.
- `frequency` is in **hertz** (cycles per second). Convert to angular yourself.
- `phase` is in **radians**.
- `t` is a numpy array of sample times in seconds.
- The function returns a numpy array of the same shape as `t`.

Then implement `period(frequency)` and `angular_frequency(frequency)` as
one-line helpers. These are trivial, but it's worth committing the
relationships to muscle memory.

Run:
    uv run python -m pytest sections/02_ac_sinusoids/exercises/01_sinusoid_generator.py -v
"""

from __future__ import annotations

import numpy as np
import pytest
import math


# ============================================================================
# YOUR IMPLEMENTATION
# ============================================================================

def sinusoid(
    amplitude: float,
    frequency: float,
    phase: float,
    t: np.ndarray,
) -> np.ndarray:
    """Return amplitude * cos(2*pi*frequency*t + phase), evaluated at every t."""
    # TODO: implement
    V = amplitude * np.cos((2*math.pi*frequency*t) + phase)
    return V


def angular_frequency(frequency: float) -> float:
    """Return ω = 2πf."""
    omega = 2*math.pi*frequency
    return omega


def period(frequency: float) -> float:
    """Return T = 1/f."""
    # TODO: implement
    period = 1/frequency
    return period


# ============================================================================
# TESTS
# ============================================================================

def test_sample_at_t_zero():
    # v(0) = V_m * cos(phi)
    t = np.array([0.0])
    v = sinusoid(amplitude=10.0, frequency=50.0, phase=0.0, t=t)
    assert np.isclose(v[0], 10.0)

    v = sinusoid(amplitude=10.0, frequency=50.0, phase=np.pi / 2, t=t)
    assert np.isclose(v[0], 0.0, atol=1e-12)

    v = sinusoid(amplitude=10.0, frequency=50.0, phase=np.pi, t=t)
    assert np.isclose(v[0], -10.0)


def test_period_of_50_hz_signal():
    # At t = T (one full period), the signal should return to its t=0 value.
    f = 50.0
    T = 1 / f
    t = np.array([0.0, T])
    v = sinusoid(amplitude=1.0, frequency=f, phase=0.3, t=t)
    assert np.isclose(v[0], v[1])


def test_quarter_period_phase_shift():
    # A pure cosine peaks at t=0. A cosine with phi=-pi/2 is a sine; it peaks
    # at t = T/4. Verify by checking the peak location.
    f = 60.0
    T = 1 / f
    t = np.array([T / 4])
    v = sinusoid(amplitude=5.0, frequency=f, phase=-np.pi / 2, t=t)
    assert np.isclose(v[0], 5.0)


def test_amplitude_scales_linearly():
    t = np.linspace(0, 0.02, 100)
    v1 = sinusoid(1.0, 50.0, 0.0, t)
    v3 = sinusoid(3.0, 50.0, 0.0, t)
    assert np.allclose(v3, 3.0 * v1)


def test_output_shape_matches_input():
    t = np.linspace(0, 0.1, 1000)
    v = sinusoid(1.0, 50.0, 0.0, t)
    assert v.shape == t.shape


def test_angular_frequency():
    assert np.isclose(angular_frequency(50.0), 2 * np.pi * 50.0)
    assert np.isclose(angular_frequency(60.0), 2 * np.pi * 60.0)


def test_period_helper():
    assert np.isclose(period(50.0), 0.02)
    assert np.isclose(period(60.0), 1 / 60)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
