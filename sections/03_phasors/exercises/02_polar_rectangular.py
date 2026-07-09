"""Exercise 02 — Polar ↔ rectangular conversions.

Read concepts.md section 4 before starting.

TASK
----
A phasor is a complex number, and you'll switch between its two
representations all the time:

    polar:        V = V_m * e^{jφ}  =  V_m ∠ φ
    rectangular:  V = a + j b

Implement the two conversions and a couple of helpers.

1. `polar_to_rect(magnitude, angle)` — return `magnitude * cos(angle)
   + 1j * magnitude * sin(angle)` as a complex number. Equivalent to
   `magnitude * cmath.exp(1j * angle)`.

2. `rect_to_polar(z)` — given a complex z, return the tuple
   `(magnitude, angle)`. Use `atan2` semantics (i.e. cmath.phase or
   np.angle), so phases in all four quadrants come out correctly.

3. `add_polar(m1, a1, m2, a2)` — add two phasors given in polar form
   and return the sum in polar form. The trick is to convert to
   rectangular, add the real and imaginary parts, and convert back.
   This is the whole reason phasors are useful: addition is trivial
   in rectangular form.

You should not need any trig identities — just `cmath.exp`, `abs`,
`cmath.phase`.

Run:
    uv run python -m pytest sections/03_phasors/exercises/02_polar_rectangular.py -v
"""

from __future__ import annotations

import cmath
import math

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
    


# ============================================================================
# TESTS
# ============================================================================

def test_polar_to_rect_unit_circle():
    # 1 ∠ 0 = 1 + 0j.
    assert np.isclose(polar_to_rect(1.0, 0.0), 1 + 0j)
    # 1 ∠ π/2 = 0 + 1j = j.
    assert np.isclose(polar_to_rect(1.0, math.pi / 2), 1j)
    # 1 ∠ π = -1 + 0j.
    assert np.isclose(polar_to_rect(1.0, math.pi), -1 + 0j)
    # 1 ∠ -π/2 = 0 - 1j = -j.
    assert np.isclose(polar_to_rect(1.0, -math.pi / 2), -1j)


def test_polar_to_rect_scaling():
    # Magnitude scales both components equally.
    z = polar_to_rect(5.0, math.pi / 4)
    assert np.isclose(z, 5 * (math.sqrt(2) / 2) * (1 + 1j))


def test_rect_to_polar_basic():
    m, a = rect_to_polar(3 + 4j)
    assert np.isclose(m, 5.0)
    assert np.isclose(a, math.atan2(4, 3))


def test_rect_to_polar_quadrants():
    # Test all four quadrants — the whole point of atan2.
    for z, expected_angle in [
        (1 + 1j, math.pi / 4),
        (-1 + 1j, 3 * math.pi / 4),
        (-1 - 1j, -3 * math.pi / 4),
        (1 - 1j, -math.pi / 4),
    ]:
        _, a = rect_to_polar(z)
        assert np.isclose(a, expected_angle), f"failed for z={z}"


def test_round_trip_polar_rect_polar():
    for m, a in [(1.0, 0.0), (5.0, 0.7), (2.5, -1.2), (10.0, math.pi - 0.01)]:
        z = polar_to_rect(m, a)
        m2, a2 = rect_to_polar(z)
        assert np.isclose(m, m2)
        assert np.isclose(a, a2)


def test_add_polar_orthogonal_pythagorean():
    # 3 ∠ 0 + 4 ∠ π/2  →  rectangular 3 + 4j → polar 5 ∠ atan2(4,3).
    # This is the worked example from concepts.md §5.
    m, a = add_polar(3.0, 0.0, 4.0, math.pi / 2)
    assert np.isclose(m, 5.0)
    assert np.isclose(a, math.atan2(4, 3))


def test_add_polar_in_phase():
    # Two in-phase phasors add as ordinary positive reals.
    m, a = add_polar(2.0, 0.5, 3.0, 0.5)
    assert np.isclose(m, 5.0)
    assert np.isclose(a, 0.5)


def test_add_polar_antiphase_cancellation():
    # Equal magnitude, 180° apart → cancels to zero.
    m, _ = add_polar(7.0, 0.3, 7.0, 0.3 + math.pi)
    assert np.isclose(m, 0.0, atol=1e-12)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
