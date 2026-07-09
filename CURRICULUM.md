# Curriculum — AC Power Flow in Distribution Networks

A bottom-up course. Each section builds on the previous. You implement; verification follows.

Status legend: ✅ built · 🚧 next · ⬜ planned (built when we get there).

---

## Part I — Electrical fundamentals

The physics of a single circuit, with the linear algebra of multi-node analysis baked in from day one.

| #  | Section                                | Status | What you build |
|----|----------------------------------------|--------|----------------|
| 01 | [DC circuits & nodal analysis](sections/01_dc_circuits_and_nodal/concepts.md) | ✅ | DC nodal solver: $G\mathbf{v}=\mathbf{i}$ |
| 02 | [AC sinusoids](sections/02_ac_sinusoids/concepts.md) | ✅ | Generate / visualise sinusoidal signals; RMS, frequency, phase |
| 03 | [Phasors](sections/03_phasors/concepts.md) | ✅     | Convert between time-domain and phasor representations |
| 04 | [Impedance & admittance](sections/04_impedance_admittance/concepts.md) | 🚧     | Model R, L, C in steady-state AC; $Z$, $Y$, $|Z|\angle\theta$ |
| 05 | Complex power                          | ⬜     | Compute $S = VI^*$, decompose into $P$ and $Q$ |

## Part II — Network modelling

From one component to many — the multi-bus problem.

| #  | Section                          | Status | What you build |
|----|----------------------------------|--------|----------------|
| 06 | Network equations                | ⬜     | Generalise nodal analysis to AC multi-bus systems |
| 07 | Y-bus matrix                     | ⬜     | Build $Y_\text{bus}$ from line/transformer data |
| 08 | Bus types: slack, PQ, PV         | ⬜     | Encode the unknowns/knowns at each bus type |

## Part III — Power flow methods

Solve the nonlinear power balance equations.

| #  | Section                                          | Status | What you build |
|----|--------------------------------------------------|--------|----------------|
| 09 | DC power flow                                    | ⬜     | Linearised approximation: $\mathbf{P} = \mathbf{B}\boldsymbol{\theta}$ |
| 10 | AC power flow — Gauss–Seidel                     | ⬜     | Iterative solver; understand convergence behaviour |
| 11 | AC power flow — Newton–Raphson                   | ⬜     | Jacobian-based solver, the workhorse of transmission tools |
| 12 | Radial networks — backward/forward sweep         | ⬜     | The method most distribution tools (incl. OpenDSS) actually use |

## Part IV — Distribution-specific concerns

Where distribution diverges from transmission, and why OpenDSS exists.

| #  | Section                              | Status | What you build |
|----|--------------------------------------|--------|----------------|
| 13 | Unbalanced three-phase               | ⬜     | Extend Y-bus and power flow to 3-phase asymmetric networks |
| 14 | Distribution components              | ⬜     | Models for transformers, regulators, ZIP loads, distributed lines |
| 15 | Typical analyses                     | ⬜     | Voltage profile, losses, Q support, voltage collapse |
| 16 | Reverse power flow & DER             | ⬜     | Model DER injection; detect/quantify reverse flow when generation exceeds local load |
| 17 | Voltage support & reactive power     | ⬜     | $P$–$Q$ injection, smart-inverter Volt-VAR/Volt-Watt control, voltage regulation via $Q$ |

## Part V — OpenDSS

Use a real tool, having earned the right to.

| #  | Section                              | Status | What you build |
|----|--------------------------------------|--------|----------------|
| 18 | OpenDSS intro                        | ⬜     | Drive OpenDSS from Python via `OpenDSSDirect.py` |
| 19 | OpenDSS vs your solver               | ⬜     | Run the same case both ways; reconcile differences |
| 20 | Capstone — feeder study              | ⬜     | A small realistic feeder analysis with reporting |

---

## Skills you should have at the end

- Read a one-line-diagram and a OpenDSS `.dss` deck fluently.
- Build a Y-bus matrix from line/transformer parameters.
- Solve a balanced AC power flow with Newton–Raphson, by hand if needed.
- Run an unbalanced three-phase power flow on a real feeder in OpenDSS.
- Diagnose convergence failures, voltage violations, and reactive power issues.
- Model DER injection, reverse power flow, and reactive voltage support (smart-inverter Volt-VAR).
- Know when to use BFS vs Newton–Raphson, and why.
