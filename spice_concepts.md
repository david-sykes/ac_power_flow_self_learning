# SPICE — Concepts & Reference

> A working reference for using SPICE alongside the solvers you build in this curriculum. Two goals: be **fluent** with the netlist language (every SPICE tool speaks it), and drive simulations from Python via **PySpice** so results land next to your numpy answers.

The approach in this doc: every PySpice call is shown next to the **netlist line it generates**. Read PySpice on the left, learn netlist syntax on the right. To see the netlist any PySpice circuit produces, just `print(circuit)`.

---

## 1. What SPICE is, in one paragraph

SPICE (Simulation Program with Integrated Circuit Emphasis) solves circuit equations numerically. You describe a circuit as a **netlist** — a flat text file listing components, the nodes they connect to, and what to analyse. SPICE then assembles KCL at every node, KVL across every component, and solves the system: linearly for DC and AC, by Newton iteration for nonlinear elements, by time-stepping for transients. It's doing exactly what you're building in section 01 — $G\mathbf{v}=\mathbf{i}$ — with an industrial-grade numerical core and a richer component library.

We use **ngspice** (the open-source engine) driven by **PySpice** (Python wrapper). The netlists PySpice emits also run unchanged in LTspice.

---

## 2. Install & sanity check

```bash
brew install ngspice          # macOS
uv add PySpice                # or: pip install PySpice
```

```python
from PySpice.Spice.Netlist import Circuit
from PySpice.Unit import u_V, u_Ohm

c = Circuit('hello')
c.V('in', 1, c.gnd, 10@u_V)
c.R(1, 1, c.gnd, 1@u_Ohm)
print(c)                                              # ← dumps the netlist
print(float(c.simulator().operating_point()['1'][0])) # → 10.0
```

The `print(c)` call is the single most useful debugging tool. Use it every time something surprises you.

---

## 3. The mental model: nodes are labels, components are edges

A SPICE circuit is a **graph**, exactly like the one in section 01:

- A **node** is a junction in the circuit — a point where wires (or component terminals) meet. In SPICE, a node is just a **name** (a string or integer). You don't "declare" nodes — they spring into existence the first time you mention them.
- A **component** (resistor, capacitor, source...) is an **edge**. It always connects exactly two nodes (one-port elements like R, L, C, V, I) or four nodes (two-port elements like controlled sources, transformers).

**Two components are electrically connected when they share a node name.** That's the whole wiring model. There's no `connect()` call — you wire things together by writing the same node label on both sides.

```python
c.R(1, 'a', 'b', 100@u_Ohm)   # R1: edge between nodes 'a' and 'b'
c.R(2, 'b', 'c', 200@u_Ohm)   # R2: edge between nodes 'b' and 'c'
# R1 and R2 are wired in series because they both touch node 'b'.
```

The corresponding netlist:

```spice
R1   a   b   100
R2   b   c   200
```

Picture the graph:

```
 (a) --[R1=100Ω]-- (b) --[R2=200Ω]-- (c)
```

Three nodes (`a`, `b`, `c`), two edges (`R1`, `R2`). Node `b` is the junction. Nothing else is needed — the netlist *is* the edge list.

### Ground is just a node, but a special one

```python
c = Circuit('My circuit')
c.gnd                       # → the string '0'
```

```spice
.title My circuit
* (no special line needed — '0' is reserved as ground)
.end
```

Node `0` (a.k.a. `c.gnd`) is the **voltage reference**: SPICE fixes $V_0 = 0$ and reports every other node voltage relative to it. This is exactly the `ref` you delete out of the conductance matrix in section 01. **Every node must have a DC path back to ground**, otherwise the matrix is singular and SPICE refuses to solve.

### Node names

- Integers and strings both work: `1`, `'a'`, `'out'`, `'bus_42'` are all valid node labels.
- They're treated as **opaque identifiers**. `1` and `'1'` resolve to the same node in PySpice, but stay consistent or you'll confuse yourself.
- Names are case-sensitive in ngspice ≥ 23 with the right options, but most netlists treat them as case-insensitive. Stick to one casing.

---

## 4. The parallel: PySpice ↔ netlist

For every component below, the Python on the left produces the netlist line on the right (what `print(circuit)` shows you, and what ngspice consumes). Every call follows the same shape: **name, node A, node B, value**.

### 4.1 Resistors

```python
c.R(1,      'a',  'b',    100@u_Ohm)
c.R('load',  2,   c.gnd,  4.7@u_kOhm)
```

```spice
R1     a   b   100
Rload  2   0   4.7k
```

Arguments, in order:

| Position | Name in this doc  | Meaning                                                 |
|----------|-------------------|---------------------------------------------------------|
| 1st      | `name`            | Suffix appended to `R` to form the device ID. `R(1, ...)` → device `R1`; `R('load', ...)` → device `Rload`. Must be unique among resistors. |
| 2nd      | `node_a`          | One terminal of the resistor.                            |
| 3rd      | `node_b`          | The other terminal.                                      |
| 4th      | `value`           | Resistance. `100@u_Ohm` → `100`; `4.7@u_kOhm` → `4.7k`. The `@` is PySpice's units operator. |

Resistors are symmetric — there's no `+`/`−` end, so the order of `node_a` and `node_b` doesn't matter for the physics. (It only affects the *sign convention* if you later ask "what is the current from a to b?".)

**The classic gotcha:** in SPICE, `M` means **milli**, not mega. `1Meg` is one megaohm. PySpice's `u_MOhm` correctly emits `Meg`; raw netlist users get bitten constantly.

### 4.2 Voltage sources

```python
c.V('src', 1,    c.gnd, 5@u_V)
c.V(2,     'in', 'out', 'DC 0 AC 1')    # AC stimulus, DC=0
```

```spice
Vsrc   1    0    5
V2     in   out  DC 0 AC 1
```

| Position | Name        | Meaning                                                              |
|----------|-------------|----------------------------------------------------------------------|
| 1st      | `name`      | Suffix → device ID (`V('src', ...)` → `Vsrc`).                        |
| 2nd      | `node_pos`  | The **+** terminal. SPICE will hold this at `value` volts above `node_neg`. |
| 3rd      | `node_neg`  | The **−** terminal.                                                   |
| 4th      | `value`     | DC voltage (or a `'DC ... AC ...'` string for AC analysis).            |

**Polarity matters.** `c.V('src', 1, 0, 5)` says $V_1 - V_0 = 5\,\text{V}$. Swap the two node args and you've flipped the sign.

**Reported current sign:** `analysis.branches['vsrc']` returns the current flowing from `node_pos` → `node_neg` **inside the source**, which is the same as the current flowing **out of `node_neg`** into the external circuit. If you want "current delivered to the load by the + terminal," negate it.

### 4.3 Current sources

```python
c.I('inj', c.gnd, 1, 2@u_A)
```

```spice
Iinj   0    1    2
```

| Position | Name        | Meaning                                                          |
|----------|-------------|------------------------------------------------------------------|
| 1st      | `name`      | Suffix → device ID.                                              |
| 2nd      | `node_from` | The source's `+` terminal (arrow tail in schematic diagrams).     |
| 3rd      | `node_to`   | The source's `−` terminal (arrow head).                           |
| 4th      | `value`     | Current magnitude.                                                |

**The current flows from `node_from` → `node_to` *through the source itself*, which means it leaves the source at `node_to` and is injected into the external circuit there.** So `c.I('inj', 0, 1, 2)` injects **+2 A into node 1**, returning to ground. This is the opposite reading from a voltage source's `+`/`−`, and is the single most error-prone bit of SPICE syntax. Sketch the arrow on paper if unsure.

### 4.4 Inductors and capacitors

```python
c.L(1, 'a', 'b',   10@u_mH)
c.C(1, 'a', c.gnd, 100@u_uF)
```

```spice
L1   a   b   10m
C1   a   0   100u
```

Same shape as resistors: `name, node_a, node_b, value`. Symmetric — order doesn't matter.

At DC, an inductor is a short (zero ohms) and a capacitor is an open (infinite ohms). So a node connected to ground **only through a capacitor** is floating at DC — SPICE will refuse to solve. Anchor it with a large bleed resistor (e.g. `1G` ohms to ground) if you must.

### 4.5 Controlled sources (we'll need these later for transformers)

```python
c.VoltageControlledVoltageSource('amp', 'out', c.gnd, 'in', c.gnd, 10)
c.VoltageControlledCurrentSource('gm',  'out', c.gnd, 'in', c.gnd, 0.1)
```

```spice
Eamp  out  0   in  0   10
Ggm   out  0   in  0   0.1
```

These are **two-port** elements: four node arguments instead of two. Reading them: `(name, out_pos, out_neg, ctrl_pos, ctrl_neg, gain)`. The output port forces a voltage (or current) proportional to the voltage measured across the control port. Letter codes: `E` = VCVS, `G` = VCCS, `H` = CCVS, `F` = CCCS.

### 4.6 Putting it together — a voltage divider

```python
c = Circuit('divider')
c.V('src', 'in', c.gnd, 10@u_V)
c.R(1, 'in',  'out', 1@u_kOhm)
c.R(2, 'out', c.gnd, 1@u_kOhm)
```

`print(c)`:

```spice
.title divider
Vsrc  in   0   10
R1    in   out 1k
R2    out  0   1k
.end
```

Read the netlist top-to-bottom: a 10 V source between `in` and ground, then two 1 kΩ resistors in series from `in` → `out` → ground. By inspection, `V(out) = 5`.

```python
print(float(c.simulator().operating_point()['out'][0]))   # → 5.0
```

---

## 5. Analyses — the directives at the bottom of the netlist

Every netlist ends with one or more analysis directives. PySpice exposes these as methods on the simulator object.

### `.op` — DC operating point (the section-01 case)

```python
analysis = c.simulator().operating_point()
```

```spice
.op
```

Solves $G\mathbf{v} = \mathbf{i}$ once. Returns float voltages at every node and float currents through every voltage source / inductor.

### `.dc` — sweep a source

```python
analysis = c.simulator().dc(Vsrc=slice(0, 10, 0.5))
```

```spice
.dc Vsrc 0 10 0.5
```

Repeats `.op` while varying `Vsrc` from 0 → 10 V in 0.5 V steps. Good for I–V curves.

### `.ac` — small-signal AC (sections 03–05 territory)

```python
analysis = c.simulator().ac(start_frequency=50, stop_frequency=50,
                            number_of_points=1, variation='lin')
```

```spice
.ac lin 1 50 50
```

Linearises around the operating point, solves at each frequency. Returns **complex** node voltages — phasors, exactly the representation you'll build by hand in section 03. Sources need an `AC` magnitude (see §4.2) or they contribute zero stimulus.

### `.tran` — transient

```python
analysis = c.simulator().transient(step_time=10@u_us, end_time=100@u_ms)
```

```spice
.tran 10u 100m
```

Time-stepping integration. Use when you actually want waveforms.

---

## 6. Reading results

```python
analysis['out']              # 1-element waveform; index [0] for the scalar
float(analysis['out'][0])    # → the actual operating-point voltage
analysis.branches['vsrc'][0] # current through Vsrc — note the LOWERCASE name
```

- Node keys are strings. `analysis['1']`, not `analysis[1]`.
- **Even `.op` results come back as 1-element arrays** with current PySpice + ngspice ≥ 44. Always index `[0]` (or wrap with `np.asarray(...)`) before calling `float()`.
- Branch keys are **lower-cased** versions of the device name.
- Only voltage sources and inductors expose a branch current. For a resistor current, compute $(V_a - V_b)/R$ yourself — or insert a `0 V` voltage source in series as an ammeter.
- `.op` values are real; `.ac` values are complex. Don't mix.

---

## 7. Verification workflow — the whole point

The pattern you'll repeat across sections 01–11:

```python
# 1. Define the circuit once, in your own data structure.
branches = [(1, 2, 1.0), (2, 0, 1.0), (1, 3, 1.0), (3, 0, 1.0), (2, 3, 1.0)]

# 2. Solve it your way.
V_mine = my_solver(branches, i_inj=...)

# 3. Build the same circuit in SPICE.
c = Circuit('verify')
c.V('src', 1, c.gnd, 1@u_V)
for i, (a, b, r) in enumerate(branches):
    c.R(i, a, b, r@u_Ohm)

# 4. Print the netlist so you can eyeball it against your branch list.
print(c)

# 5. Solve, compare.
result = c.simulator().operating_point()
V_spice = np.array([float(result[str(n)][0]) for n in range(len(V_mine))])
np.testing.assert_allclose(V_mine, V_spice, atol=1e-9)
```

Step 4 is the habit that makes this productive: a six-line netlist is something you can read with your eyes and spot transcription bugs. A six-line numpy expression isn't.

---

## 8. Worked example — section 01's bridge circuit

PySpice:

```python
c = Circuit('bridge')
c.V('src', 1, c.gnd, 1@u_V)
c.R(1, 1, 2, 1@u_Ohm)
c.R(2, 2, 0, 1@u_Ohm)
c.R(3, 1, 3, 1@u_Ohm)
c.R(4, 3, 0, 1@u_Ohm)
c.R(5, 2, 3, 1@u_Ohm)
```

The netlist it produces:

```spice
.title bridge
Vsrc  1  0  1
R1    1  2  1
R2    2  0  1
R3    1  3  1
R4    3  0  1
R5    2  3  1
.end
```

Solve and read out all four node voltages:

```python
result = c.simulator().operating_point()
V = np.array([float(result[str(n)][0]) for n in range(4)])
print(V)    # [0.0, 1.0, 0.5, 0.5]  — balanced bridge
```

That's the same voltage vector your `study_bridge()` returns. Once `verify_kcl` is fixed, you can drop the SPICE block straight into the test file as an independent oracle.

---

## 9. Common gotchas

1. **`M` vs `Meg`.** `1M` is one *milli*-ohm. Use `1Meg`, or `u_MOhm`, for mega.
2. **Never use `u_A` on current sources.** PySpice emits `1.0A`, and SPICE parses the trailing `A` as the **atto** prefix (1e-18). Results come back at ~1e-18 of expected. Pass current as a bare float: `c.I('src', 0, 1, 1.0)`. (Same trap exists in principle for any unit string that overlaps with a prefix letter — `Ohm` and `V` are safe.)
3. **Floating nodes.** Every node must have a DC path to ground. A lone capacitor doesn't count.
4. **Source-current sign.** `Vsrc`'s branch current flows + → − *inside* the source — i.e. out of the + node externally. Flip if you want "current delivered."
5. **AC magnitude on sources.** `c.V('src', 1, 0, 1@u_V)` gives DC=1, AC=0. For AC analysis write `'DC 0 AC 1'` as the value.
6. **Numeric vs string node names.** `c.gnd == '0'`. Stay consistent — `1` and `'1'` are the same node, but in mixed code your eyes will lie to you.
7. **`.op` is float, `.ac` is complex.** Different return types, different operators.
8. **Branch-current keys are lowercase.** `analysis.branches['vsrc']`, not `'Vsrc'`.
9. **Reading ground voltage.** `result['0']` won't exist — ground is implicitly $V=0$. Skip it or write a 0 in by hand when assembling the full voltage vector.

---

## 10. References

- **ngspice manual** — long, dense, authoritative. <https://ngspice.sourceforge.io/docs.html>
- **PySpice docs & examples** — <https://pyspice.fabrice-salvaire.fr/>
- **Berkeley SPICE page** — historical and conceptual. <https://bwrcs.eecs.berkeley.edu/Classes/IcBook/SPICE/>
