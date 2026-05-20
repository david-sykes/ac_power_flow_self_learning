"""Exercise 03 — Paper-style problems.

This file is short maths-style exercises. For each, derive the answer on
paper using concepts.md, then drop the numerical result into the test
expectations. The tests check that you arrived at the right number.

These aren't deep computations — they're fluency drills for the four
quantities (V_m, ω, f, T, φ) and their relationships.

Read concepts.md sections 2, 4, 5, 6, 8 before doing these.

Run:
    uv run python -m pytest sections/02_ac_sinusoids/exercises/04_paper_problems.py -v
"""

from __future__ import annotations

import math
import numpy as np
import pytest


# ============================================================================
# YOUR ANSWERS — replace each `...` with the number you derive on paper.
# Use math.pi and math.sqrt; no numpy or simulation needed.
# ============================================================================

# Q1. UK mains is 230 V RMS at 50 Hz, phase 0 at t=0.
#     Write its time-domain expression v(t) = V_m * cos(ω t + φ).
#     What is V_m to 3 d.p.? What is ω to 3 d.p.?
Q1_V_m: float = 325.269      # peak voltage in volts
Q1_omega: float =  314.159   # angular frequency in rad/s


# Q2. A signal is given as v(t) = 50 * sin(2π · 60 · t + 0.4) volts.
#     Rewrite it in our cosine canonical form v(t) = V_m * cos(2π · f · t + φ).
#     What is the equivalent phase φ in radians? (Hint: sin θ = cos(θ - π/2).)
Q2_phi_cosine_form: float = 0.4 - math.pi / 2


# Q3. A current waveform has period T = 4 ms. What is its frequency in Hz?
#     What is its angular frequency in rad/s (to 3 d.p.)?
Q3_frequency_hz: float = 250
Q3_angular_frequency: float = 250*math.pi*2


# Q4. A signal v(t) = 10 + 6·cos(2π · 50 · t) volts is applied across a 2 Ω resistor.
#     What is the RMS value of v(t) (to 4 d.p.)?
#     What is the average power dissipated in the resistor (to 3 d.p.)?
Q4_rms: float = math.sqrt(10**2 + (6/math.sqrt(2))**2)                # in volts
Q4_average_power: float =   Q4_rms**2 / 2    # in watts


# Q5. Two signals at 50 Hz:
#         v_a(t) = 100 cos(ω t + π/6)
#         v_b(t) = 100 cos(ω t - π/3)
#     What is the phase lead of v_a over v_b in radians?
#     Convert that phase difference to a **time delay** in milliseconds.
#     (Hint: Δt = Δφ / ω. Positive Δt means v_a leads — its peak arrives earlier.)
Q5_phase_lead_radians: float = (math.pi / 6) - (-math.pi/3)
Q5_time_delay_ms: float = Q5_phase_lead_radians / (50*2*math.pi) *1000


# ============================================================================
# TESTS
# ============================================================================

def test_q1_uk_mains():
    assert math.isclose(Q1_V_m, 230 * math.sqrt(2), rel_tol=1e-3)
    assert math.isclose(Q1_omega, 2 * math.pi * 50, rel_tol=1e-3)


def test_q2_sin_to_cos():
    # sin(θ) = cos(θ - π/2), so the cosine-form phase is 0.4 - π/2.
    assert math.isclose(Q2_phi_cosine_form, 0.4 - math.pi / 2, abs_tol=1e-6)


def test_q3_period_to_frequency():
    assert math.isclose(Q3_frequency_hz, 250.0, rel_tol=1e-6)
    assert math.isclose(Q3_angular_frequency, 2 * math.pi * 250, rel_tol=1e-3)


def test_q4_rms_and_power():
    # V_rms^2 = V_dc^2 + V_m^2 / 2 = 100 + 18 = 118 → V_rms = sqrt(118).
    expected_rms = math.sqrt(118)
    assert math.isclose(Q4_rms, expected_rms, rel_tol=1e-4)
    # P_avg = V_rms^2 / R = 118 / 2 = 59 W.
    assert math.isclose(Q4_average_power, 59.0, rel_tol=1e-3)


def test_q5_phase_to_time_delay():
    # Lead = π/6 - (-π/3) = π/6 + π/3 = π/2 radians.
    assert math.isclose(Q5_phase_lead_radians, math.pi / 2, abs_tol=1e-6)
    # Δt = (π/2) / (2π · 50) = 1 / 200 s = 5 ms.
    assert math.isclose(Q5_time_delay_ms, 5.0, rel_tol=1e-3)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
