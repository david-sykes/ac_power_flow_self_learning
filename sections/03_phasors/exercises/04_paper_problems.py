"""Exercise 04 — Paper-style problems on phasors.

For each question, derive the answer on paper using concepts.md sections
2–7, then drop the numerical result into the test expectations. The
tests check that you arrived at the right number.

These are fluency drills. You should be able to do them without code —
the point is to practise moving between time-domain expressions, polar
phasors, and rectangular phasors in your head.

Read concepts.md before starting.

Run:
    uv run python -m pytest sections/03_phasors/exercises/04_paper_problems.py -v
"""

from __future__ import annotations

import cmath
import math

import numpy as np
import pytest


# ============================================================================
# YOUR ANSWERS — replace each `...` with the number you derive on paper.
# Use math.pi, math.sqrt, cmath.exp; no numerical solver required.
# Use the *peak-magnitude* phasor convention throughout
# (V_m * e^{jφ}, NOT V_rms * e^{jφ}) — concepts.md §9.
# ============================================================================

# Q1. v(t) = 50 cos(ω t + π/6).
#     Write its phasor in polar form (magnitude and angle in radians)
#     and in rectangular form (real and imaginary parts).
Q1_magnitude: float = 50
Q1_angle_rad: float = math.pi / 6
Q1_real: float = (Q1_magnitude * cmath.exp(1j*Q1_angle_rad)).real
Q1_imag: float = (Q1_magnitude * cmath.exp(1j*Q1_angle_rad)).imag


# Q2. v(t) = 10 sin(ω t + π/4).
#     Convert to canonical cosine form first, then write its phasor in
#     polar form. (Hint: sin θ = cos(θ - π/2).)
Q2_magnitude: float = 10
Q2_angle_rad: float = math.pi/4 - math.pi/2


# Q3. Two voltages at the same ω:
#         v_a(t) =  6 cos(ω t)
#         v_b(t) =  8 cos(ω t + π/2)
#     Their sum v_a(t) + v_b(t) = V_m cos(ω t + φ). What are V_m and φ?
#     (Phasor sum: 6 + 8j.)
Q3_sum_magnitude: float = math.sqrt(6**2+8**2)
Q3_sum_phase_rad: float = (math.atan2(8,6))


# Q4. A current phasor (peak-magnitude convention) is I = 2 - 2j amps.
#     What is its peak amplitude (to 4 d.p.)?
#     What is its phase in radians (to 4 d.p.)?
#     Write i(t) as a cosine — what's the angle that goes in cos(ω t + ...)?
Q4_peak: float = math.sqrt(8)
Q4_phase_rad: float = (math.atan2(-2,2))


# Q5. A voltage phasor is V = 100 ∠ π/3 V (peak-magnitude convention,
#     phase in radians).
#     Its derivative dv/dt has phasor jω V (concepts.md §7), with
#     ω = 2π · 50 rad/s.
#     What is the *peak amplitude* of dv/dt (to 2 d.p.)?
#     What is its *phase* in radians (to 4 d.p., in (-π, π])?
Q5_derivative_peak: float = 100*2*math.pi*50
Q5_derivative_phase_rad: float = math.pi/3 + math.pi/2


# Q6. Conversion between phasor conventions.
#     A power engineer hands you a phasor V_rms = 230 ∠ 0 V (RMS-magnitude
#     convention, as is standard in power). What is the equivalent
#     *peak-magnitude* phasor V_peak in rectangular form?
#     (Hint: only the magnitude changes; the angle is identical.)
Q6_peak_real: float = 230 * math.sqrt(2)
Q6_peak_imag: float = 0


# ============================================================================
# TESTS
# ============================================================================

def test_q1_phasor_of_50_cos_pi_over_6():
    assert math.isclose(Q1_magnitude, 50.0, rel_tol=1e-6)
    assert math.isclose(Q1_angle_rad, math.pi / 6, rel_tol=1e-6)
    # Rectangular: 50 cos(π/6) + j 50 sin(π/6) = 25√3 + 25j.
    assert math.isclose(Q1_real, 50 * math.cos(math.pi / 6), rel_tol=1e-4)
    assert math.isclose(Q1_imag, 25.0, rel_tol=1e-4)


def test_q2_sin_to_phasor():
    # 10 sin(ω t + π/4) = 10 cos(ω t + π/4 - π/2) = 10 cos(ω t - π/4).
    assert math.isclose(Q2_magnitude, 10.0, rel_tol=1e-6)
    assert math.isclose(Q2_angle_rad, -math.pi / 4, rel_tol=1e-6)


def test_q3_orthogonal_sum():
    # 6 + 8j → |·| = 10, angle = atan2(8, 6) = atan(4/3).
    assert math.isclose(Q3_sum_magnitude, 10.0, rel_tol=1e-6)
    assert math.isclose(Q3_sum_phase_rad, math.atan2(8, 6), rel_tol=1e-6)


def test_q4_rect_to_polar_lower_right_quadrant():
    # 2 - 2j → |·| = 2√2 ≈ 2.8284, angle = -π/4 (fourth quadrant).
    assert math.isclose(Q4_peak, 2 * math.sqrt(2), abs_tol=1e-4)
    assert math.isclose(Q4_phase_rad, -math.pi / 4, abs_tol=1e-4)


def test_q5_derivative_scales_by_jomega():
    # jω rotates by +π/2 and multiplies magnitude by ω = 2π·50 = 314.159…
    omega = 2 * math.pi * 50
    expected_peak = omega * 100  # 31415.93…
    expected_phase = math.pi / 3 + math.pi / 2
    # Wrap into (-π, π]: π/3 + π/2 = 5π/6, which is already in range.
    expected_phase = math.atan2(math.sin(expected_phase), math.cos(expected_phase))
    assert math.isclose(Q5_derivative_peak, expected_peak, rel_tol=1e-3)
    assert math.isclose(Q5_derivative_phase_rad, expected_phase, abs_tol=1e-4)


def test_q6_rms_to_peak_phasor():
    # V_peak = √2 · V_rms ∠ same_angle. Rectangular: 230√2 + 0j.
    assert math.isclose(Q6_peak_real, 230 * math.sqrt(2), rel_tol=1e-4)
    assert math.isclose(Q6_peak_imag, 0.0, abs_tol=1e-6)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
