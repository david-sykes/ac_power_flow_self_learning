# Section 04 — Impedance & admittance

> **Why this section.** Section 03 ended with a promise: the derivative-as-multiplication trick ($d/dt \leftrightarrow j\omega$) turns the calculus of R, L, C into algebra. This section cashes that promise. We take each component's defining equation — a resistor's Ohm's law, an inductor's $v = L\,di/dt$, a capacitor's $i = C\,dv/dt$ — assume a sinusoidal steady state, phasorise, and read off a single complex number, the **impedance** $Z$, that relates the voltage phasor to the current phasor by $\mathbf{V} = Z\,\mathbf{I}$. From that point on, an AC circuit at a fixed frequency obeys exactly the same nodal algebra as the DC resistor networks of section 01 — Ohm's law, KVL, KCL — but with complex numbers in place of reals. That is the whole reason phasors were worth building.

We stay with **peak-magnitude phasors** (section 03 §9) throughout this section; the switch to RMS happens in section 05 when power arrives. Every impedance identity here is convention-independent anyway — impedance is a *ratio* of two phasors, so the $\sqrt{2}$ cancels.

---

## 1. The recipe

For each component we follow the same four steps (the recipe from section 03 §11):

1. **Write the constitutive law** in the time domain — the physics of the component.
2. **Assume sinusoidal steady state:** a current $i(t) = I_m\cos(\omega t + \phi)$ flows, with phasor $\mathbf{I} = I_m e^{j\phi}$. Ask what voltage results.
3. **Phasorise both sides** using section 03's dictionary — in particular $d/dt \leftrightarrow \times\, j\omega$ and $\int dt \leftrightarrow \times\, 1/(j\omega)$.
4. **Form the ratio** $Z \equiv \mathbf{V}/\mathbf{I}$. Because both phasors carry the same $e^{j\omega t}$, the ratio is a pure complex number with no time in it. That number *is* the impedance.

Impedance is defined by

$$
\boxed{\; Z \;\equiv\; \frac{\mathbf{V}}{\mathbf{I}} \qquad\Longleftrightarrow\qquad \mathbf{V} = Z\,\mathbf{I} \;}
$$

This is **Ohm's law for phasors.** It looks identical to $V = RI$ from section 01, and that resemblance is the point: $Z$ plays the role $R$ did, but it is complex, so it encodes *both* a magnitude scaling and a phase shift (section 03 §6, the master operation — multiply a phasor by a complex constant). $Z$ is measured in ohms.

Throughout we use the **passive sign convention**: the reference direction for $\mathbf{I}$ points into the $+$ terminal of $\mathbf{V}$, so a positive $Z$ absorbs power. Same convention as section 01.

---

## 2. Resistor — $Z_R = R$

**Constitutive law:** $v(t) = R\,i(t)$. No derivatives; the voltage tracks the current instantaneously.

**Phasorise.** Multiplying a signal by the real constant $R$ scales its phasor by $R$ (section 03 §6, row 3):

$$
\mathbf{V} = R\,\mathbf{I} \qquad\Longrightarrow\qquad Z_R = \frac{\mathbf{V}}{\mathbf{I}} = R
$$

$$
\boxed{\;Z_R = R\;}
$$

A resistor's impedance is **real and frequency-independent.** Its angle is $0$, so voltage and current are exactly in phase — the current through a resistor peaks at the same instant the voltage across it does. A resistor scales but never rotates. This is the one component whose impedance is not a story about calculus.

---

## 3. Inductor — $Z_L = j\omega L$

**Constitutive law:** an inductor opposes *changes* in its current; the voltage across it is proportional to the rate of change of current:

$$
v_L(t) = L\,\frac{di}{dt}
$$

**Assume** $i(t) = I_m\cos(\omega t + \phi)$, phasor $\mathbf{I} = I_m e^{j\phi}$.

**Phasorise.** The right-hand side is $L$ times a derivative. Multiplying by $L$ scales the phasor by $L$; the derivative multiplies the phasor by $j\omega$ (section 03 §7). So the phasor of $v_L$ is

$$
\mathbf{V} = L\,(j\omega\,\mathbf{I}) = j\omega L\,\mathbf{I}
$$

**Form the ratio:**

$$
\boxed{\;Z_L = \frac{\mathbf{V}}{\mathbf{I}} = j\omega L\;}
$$

Read what this complex number says:

- **It is purely imaginary and positive** (for $\omega, L > 0$). Its magnitude is $|Z_L| = \omega L$ and its angle is exactly $+90°$ ($+\pi/2$).
- **Voltage leads current by $90°$.** Multiplying $\mathbf{I}$ by $j\omega L$ rotates it a quarter-turn anticlockwise (section 03 §6, row 5: "$\times j$ is $+90°$"). Physically: the current is still rising through zero at the moment the voltage has already peaked. The voltage "gets there first."
- **It grows with frequency.** At DC ($\omega = 0$) an inductor is a *short circuit* ($Z_L = 0$): a steady current needs no voltage to sustain it. At high frequency it approaches an *open circuit*: it fights fast changes hard. An inductor is a low-pass element for current.

Let's verify the $90°$ claim directly in the time domain, without trusting the phasor shortcut. With $i(t) = I_m\cos(\omega t + \phi)$,

$$
v_L = L\frac{di}{dt} = -\omega L I_m \sin(\omega t + \phi) = \omega L I_m \cos\!\left(\omega t + \phi + \tfrac{\pi}{2}\right)
$$

Amplitude scaled by $\omega L$, phase advanced by $+\pi/2$ — exactly what $Z_L = \omega L\,\angle 90°$ predicts. The phasor did in one multiplication what the trig identity did in a line.

---

## 4. Capacitor — $Z_C = \dfrac{1}{j\omega C}$

**Constitutive law:** a capacitor stores charge $q = Cv$; current is the rate of change of charge, so

$$
i_C(t) = C\,\frac{dv}{dt}
$$

This time the derivative is on the *voltage*. Two equivalent ways to get the impedance; do both, they reinforce each other.

**Route A — phasorise the current equation directly.** With phasors $\mathbf{V}$, $\mathbf{I}$ and $d/dt \leftrightarrow \times\,j\omega$:

$$
\mathbf{I} = C\,(j\omega\,\mathbf{V}) = j\omega C\,\mathbf{V} \qquad\Longrightarrow\qquad \mathbf{V} = \frac{1}{j\omega C}\,\mathbf{I}
$$

**Route B — start from a current and integrate.** Since $i = C\,dv/dt$, the voltage is $v = \frac1C\int i\,dt$, and integration multiplies the phasor by $1/(j\omega)$ (section 03 §6, row 9). Same result:

$$
\mathbf{V} = \frac{1}{C}\cdot\frac{1}{j\omega}\,\mathbf{I} = \frac{1}{j\omega C}\,\mathbf{I}
$$

Either way,

$$
\boxed{\;Z_C = \frac{1}{j\omega C} = \frac{-j}{\omega C}\;}
$$

using $1/j = -j$. Read it off:

- **It is purely imaginary and negative.** Its magnitude is $|Z_C| = 1/(\omega C)$ and its angle is exactly $-90°$ ($-\pi/2$).
- **Voltage lags current by $90°$.** Multiplying by $-j$ rotates a quarter-turn *clockwise* (section 03 §6, row 6). The current leads: charge has to flow *before* the voltage across the plates can build, so the current peaks a quarter-cycle ahead of the voltage.
- **It shrinks with frequency.** At DC ($\omega = 0$) a capacitor is an *open circuit* ($|Z_C| \to \infty$): no steady current flows through a capacitor. At high frequency it approaches a *short*. A capacitor is the mirror image of an inductor.

**The inductor–capacitor duality** is exact and worth internalising: swap $L \leftrightarrow C$, swap voltage $\leftrightarrow$ current, swap leads $\leftrightarrow$ lags, swap $+90° \leftrightarrow -90°$, swap short-at-DC $\leftrightarrow$ open-at-DC. They are the same story told with the roles of $\mathbf{V}$ and $\mathbf{I}$ exchanged.

**Mnemonic — "ELI the ICE man."** In an inductor (**L**), voltage **E** leads current **I**: **E‑L‑I**. In a capacitor (**C**), current **I** leads voltage **E**: **I‑C‑E**. Silly, sticky, and it has rescued many an exam.

---

## 5. Impedance as a complex number — resistance and reactance

A general impedance combines a resistive part and a reactive part:

$$
Z = R + jX
$$

- $R = \mathrm{Re}\{Z\}$ is the **resistance** — the part that dissipates energy as heat. Always $\ge 0$ for a passive component.
- $X = \mathrm{Im}\{Z\}$ is the **reactance** — the part that stores and returns energy, producing the phase shift. It carries a **sign**, and the sign is the whole personality of the component:

| Component | Impedance $Z$ | Reactance $X$ | Sign | $\mathbf V$ vs $\mathbf I$ |
|-----------|---------------|---------------|------|----------------------------|
| Resistor  | $R$              | $0$             | —          | in phase        |
| Inductor  | $j\omega L$      | $+\omega L$     | **positive** | $\mathbf V$ leads by $90°$ |
| Capacitor | $1/(j\omega C)$  | $-1/(\omega C)$ | **negative** | $\mathbf V$ lags by $90°$  |

Inductive reactance is positive; capacitive reactance is negative. When a circuit has both, they *partially cancel* — the net $X$ tells you whether the circuit looks inductive (net $+$) or capacitive (net $-$) overall. (Full cancellation, $\omega L = 1/(\omega C)$, is resonance — a later topic.)

### The impedance triangle

Because $Z = R + jX$ is a complex number, it has a polar form too (section 03 §4):

$$
|Z| = \sqrt{R^2 + X^2}, \qquad \theta = \mathrm{atan2}(X, R)
$$

```
        imag (X)
          ↑
          │        • Z = R + jX
          │      ╱ │
     |Z|  │    ╱   │  X   (reactance)
          │  ╱ θ   │
     ─────┼────────┴────► real (R)
          │    R
```

- $|Z|$, the **magnitude**, is the factor by which the component scales the current's amplitude: $|\mathbf V| = |Z|\,|\mathbf I|$.
- $\theta$, the **impedance angle**, is the phase by which the voltage leads the current: $\angle\mathbf V - \angle\mathbf I = \theta$. This follows straight from $\mathbf V = Z\mathbf I$ and "angles add" under complex multiplication (section 03 §6).

The angle is bounded to $[-90°, +90°]$ for any passive component, because $R \ge 0$ keeps $Z$ in the right half-plane. Purely reactive elements sit exactly on the $\pm90°$ edges; a resistor sits on the $0°$ axis; a real R–L or R–C combination lands somewhere in between. That angle $\theta$ becomes the **power-factor angle** in section 05 — hold onto it.

---

## 6. Phasor Ohm's law and impedances in combination

With every component reduced to a complex $Z$, the two network laws from section 01 carry over unchanged — just complex now:

- **KVL:** phasor voltages around any loop sum to zero.
- **KCL:** phasor currents into any node sum to zero.
- **Ohm:** $\mathbf V = Z\mathbf I$ on every branch.

And the resistor-combination rules from section 01 generalise verbatim, because they were only ever consequences of KVL and KCL:

**Series — impedances add.** Elements carrying the same current (KVL around the loop):

$$
Z_\text{series} = Z_1 + Z_2 + \dots + Z_n
$$

Start the accumulator at $0$ (a zero impedance is an ideal wire — the identity for series) and add each element. This is the same identity-element pattern you used to sum phasors in section 03: the sum of *no* impedances is a short circuit.

**Parallel — admittances add** (see §7). Elements sharing the same voltage (KCL at the node):

$$
\frac{1}{Z_\text{parallel}} = \frac{1}{Z_1} + \frac{1}{Z_2} + \dots + \frac{1}{Z_n}
$$

For the common two-branch case this is the familiar product-over-sum, now complex:

$$
Z_\text{parallel} = \frac{Z_1 Z_2}{Z_1 + Z_2}
$$

Everything you could do with resistor networks in section 01 — series/parallel reduction, voltage dividers, nodal analysis — you can now do with **any** linear AC circuit at a single frequency, by replacing every $R$ with the appropriate $Z$ and every real voltage/current with a phasor. That substitution is the entire content of AC circuit analysis.

---

## 7. Admittance — the reciprocal

Just as conductance $G = 1/R$ was the natural quantity for parallel resistors and for nodal analysis in section 01, the reciprocal of impedance has its own name and symbol:

$$
\boxed{\;Y \equiv \frac{1}{Z} = \frac{\mathbf I}{\mathbf V}\;} \qquad \text{measured in siemens (S)}
$$

$\mathbf I = Y\mathbf V$ is Ohm's law written to give current from voltage. Like impedance, admittance is complex, and its parts have their own names:

$$
Y = G + jB
$$

- $G = \mathrm{Re}\{Y\}$ is the **conductance**.
- $B = \mathrm{Im}\{Y\}$ is the **susceptance**.

> **Watch the trap:** $G$ is **not** $1/R$ in general, and $B$ is **not** $1/X$. You invert the *whole complex number*, and the real and imaginary parts mix:
> $$Y = \frac{1}{R + jX} = \frac{R - jX}{R^2 + X^2} \;\Longrightarrow\; G = \frac{R}{R^2 + X^2},\quad B = \frac{-X}{R^2 + X^2}$$
> Only when $X = 0$ (pure resistor) does $G = 1/R$ collapse out. Reciprocating a complex number is not reciprocating its parts. This mistake is extremely common — reach for `1/Z` in code and let the arithmetic handle it.

Note the **sign flip**: an inductor ($X > 0$) has $B < 0$, and a capacitor ($X < 0$) has $B > 0$. Susceptance sign is opposite to reactance sign. So a capacitor, which has *negative* reactance, has *positive* susceptance — which is exactly why capacitor banks are described as *supplying* reactive power in section 05.

**Why admittance matters here:** parallel branches add in admittance (§6), and — looking ahead — the $Y_\text{bus}$ matrix that drives every power-flow solver from section 07 on is built entirely from admittances, precisely because a power network is a huge set of elements joined at shared-voltage nodes (KCL), where admittances add cleanly.

---

## 8. Frequency is a parameter, not a variable

One subtlety worth stating plainly: an impedance is a number *at a given frequency*. $Z_L = j\omega L$ and $Z_C = 1/(j\omega C)$ both contain $\omega$, so the "single complex number" for a reactive component is only fixed once you fix the frequency.

In power systems this is a non-issue in practice: the whole grid runs at one nominal frequency (50 Hz or 60 Hz), so $\omega = 2\pi f$ is a global constant and every impedance is a definite number. We compute all reactances once at that frequency and treat them as fixed for the rest of the analysis. Harmonics — currents at multiples of the fundamental — are the exception, and each harmonic is analysed at its own frequency in its own separate phasor world (section 03 §3: never add phasors of different frequencies).

The frequency dependence is nonetheless real and has teeth: it is why inductors block fast transients, why capacitor banks are sized by frequency, and why the same physical capacitor is an open circuit to DC and a short to a fast switching edge.

---

## 9. What's next

You can now assign every R, L, C a complex impedance, apply $\mathbf V = Z\mathbf I$, and reduce any single-frequency linear AC network. Section 05 asks the next question: **how much power flows?** Multiplying a voltage phasor by a current phasor gives **complex power** $S = \mathbf V\mathbf I^* = P + jQ$, where the real part $P$ is the average power dissipated (in the $R$s) and the imaginary part $Q$ is the reactive power sloshing in and out of the $L$s and $C$s. The impedance angle $\theta$ from §5 turns out to be the power-factor angle, and the reactance sign you tracked so carefully here becomes the sign of $Q$ — the quantity the back half of this course is largely about controlling. That is also where we switch from peak-magnitude to RMS phasors for good.
