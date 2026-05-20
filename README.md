# power_flow_ac

A self-paced, hands-on course on **AC power flow in distribution networks**, built from first principles up to running studies on real feeders with OpenDSS.

You write your own implementations of each layer, so by the time we reach OpenDSS you already know what it's doing under the hood.

## Quick start

```bash
# 1. Install Python deps
uv sync

# 2. (optional) Install SPICE backend for verification exercises
brew install ngspice
uv sync --extra spice

# 3. Read the curriculum
open CURRICULUM.md
```

## How a section works

Each section lives in `sections/NN_<topic>/` and contains:

- `concepts.md` — theory, derivations, worked example
- `exercises/NN_*.py` — one self-contained file per exercise: spec docstring, stub functions for you to fill in, and embedded pytest tests. Roughly 3 exercises per section.
- `notes.md` — your scratchpad (starts empty, fill in as you learn)

**Workflow per exercise:**

1. Open the exercise `.py` file
2. Read the module docstring (the spec)
3. Replace each `raise NotImplementedError` with your implementation
4. Run the embedded tests:

   ```bash
   uv run pytest sections/01_dc_circuits_and_nodal/exercises/01_conductance_matrix.py -v
   ```

5. When all tests pass, move to the next exercise

## Project layout

```
power_flow_ac/
├── README.md              ← you are here
├── CURRICULUM.md          ← course outline
├── pyproject.toml         ← uv project file
├── helpers.py             ← shared visualisation utilities
└── sections/
    ├── 01_dc_circuits_and_nodal/   ← built
    ├── 02_ac_sinusoids/            ← built as we go
    └── ...
```

## Philosophy

- **Build it before you use it.** You'll write a DC nodal solver, a Y-bus builder, Gauss–Seidel and Newton–Raphson power flow, and a backward/forward sweep — *before* touching OpenDSS.
- **Verify against real tools.** Optional SPICE / OpenDSS comparisons in later sections check your code matches battle-tested industry tools.
- **Minimum machinery, maximum physics.** No CI, no formatters, no boilerplate. Just `numpy`, `matplotlib`, `networkx`, and your brain.
