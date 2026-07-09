"""Exercise 03 — Series and parallel impedances.

Read concepts.md section 6 before starting.

TASK
----
The resistor-combination rules from section 01 carry over to AC unchanged —
they were only ever KVL and KCL. Now the arithmetic is complex.

1. `series(impedances)`  — elements carrying the same current. Impedances
   ADD:  Z = Z_1 + Z_2 + ... + Z_n.
   Accumulate from the identity element: a zero impedance is an ideal wire,
   so the series combination of NO elements is 0 (a short). Same identity-
   element trick you used to sum phasors in section 03.

2. `parallel(impedances)` — elements sharing the same voltage. ADMITTANCES
   add:  1/Z = 1/Z_1 + 1/Z_2 + ... + 1/Z_n,  so Z = 1 / Σ(1/Z_k).
   (You may assume `impedances` is non-empty and every Z is non-zero.)

`impedances` is an iterable of complex impedances. Return one complex Z.

Run:
    uv run python -m pytest sections/04_impedance_admittance/exercises/03_series_parallel.py -v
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

def series(impedances: Iterable[complex]) -> complex:
    """Total impedance of elements in series: Z = Σ Z_k."""
    # TODO: implement
    ...


def parallel(impedances: Iterable[complex]) -> complex:
    """Total impedance of elements in parallel: Z = 1 / Σ(1/Z_k)."""
    # TODO: implement
    ...


# ============================================================================
# TESTS
# ============================================================================

F = 50.0
OMEGA = 2 * math.pi * F


def test_series_of_resistors_adds():
    assert np.isclose(series([10, 20, 30]), 60.0)


def test_parallel_of_two_equal_resistors_halves():
    assert np.isclose(parallel([100, 100]), 50.0)


def test_parallel_two_branch_product_over_sum():
    # Classic product-over-sum for two branches.
    z1, z2 = complex(10, 0), complex(40, 0)
    assert np.isclose(parallel([z1, z2]), (z1 * z2) / (z1 + z2))


def test_series_r_and_l_builds_a_complex_impedance():
    # R = 10 Ω in series with a 50 mH inductor at 50 Hz.
    Z_L = 1j * OMEGA * 0.05
    Z = series([complex(10, 0), Z_L])
    assert np.isclose(Z.real, 10.0)
    assert np.isclose(Z.imag, OMEGA * 0.05)


def test_series_of_l_and_c_reactances_partially_cancel():
    # Inductive (+) and capacitive (-) reactance subtract.
    Z_L = 1j * OMEGA * 0.05          # +jωL
    Z_C = 1 / (1j * OMEGA * 100e-6)  # -j/(ωC)
    Z = series([Z_L, Z_C])
    assert np.isclose(Z.real, 0.0, atol=1e-12)
    assert np.isclose(Z.imag, Z_L.imag + Z_C.imag)


def test_single_element_passthrough():
    assert np.isclose(series([complex(3, 4)]), complex(3, 4))
    assert np.isclose(parallel([complex(3, 4)]), complex(3, 4))


def test_empty_series_is_a_short_circuit():
    # Identity element: the series combination of nothing is 0 Ω.
    assert np.isclose(series([]), 0.0)


def test_parallel_matches_admittance_sum():
    # Parallel impedance = reciprocal of the summed admittances.
    zs = [complex(10, 5), complex(0, -30), complex(20, 0)]
    Y_total = sum(1 / z for z in zs)
    assert np.isclose(parallel(zs), 1 / Y_total)


def test_parallel_lowers_impedance_magnitude():
    # Adding a parallel branch can only reduce (or equal) the magnitude
    # for like-signed reactances — sanity check on two resistors.
    assert abs(parallel([100, 100])) < abs(complex(100, 0))


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
