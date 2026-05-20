# Section 03 — Phasors

> **Why this section.** Section 02 closed with a warning: even adding two same-frequency sinusoids by trig identities is messy, and a real power network has hundreds of them. A phasor is a single complex number that fully encodes one sinusoid (once the frequency is fixed), and ordinary complex arithmetic does the work that pages of trig were doing. By the end of this section you should be able to look at $v(t) = 10\cos(\omega t + \pi/3)$ and immediately write $\mathbf{V} = 10\,e^{j\pi/3}$, and vice versa, without thinking.

This section still deals only with **signals** — R, L, C arrive in section 04, and when they do, the derivative-as-multiplication property at the end of this section is what turns them into algebraic impedances.

---

## 1. The setup — what we want phasors to be

We want a representation of a sinusoid that satisfies three properties:

1. **One signal ↔ one object.** A sinusoid is fully specified by two numbers (amplitude and phase) once the frequency is known. The representation should be a single object carrying those two numbers — not a function of $t$.
2. **Sums behave like sums.** If $v_3(t) = v_1(t) + v_2(t)$ then the representations should satisfy $\mathbf{V}_3 = \mathbf{V}_1 + \mathbf{V}_2$, without invoking trig identities every time.
3. **The time axis can be reinstated when wanted.** We must be able to recover the original $v(t)$ from $\mathbf{V}$ (with the frequency, which we know separately).

A complex number has exactly two real degrees of freedom — magnitude and angle — so it's the natural candidate. The rest of this section shows that the obvious choice, $\mathbf{V} = V_m e^{j\phi}$, satisfies all three.

---

## 2. Euler's formula and the rotating phasor

Recall:

$$
e^{j\theta} = \cos\theta + j\sin\theta
$$

This is a point on the unit circle in the complex plane at angle $\theta$ (measured anticlockwise from the positive real axis). Let $\theta$ vary linearly with time:

$$
e^{j(\omega t + \phi)} = \cos(\omega t + \phi) + j\sin(\omega t + \phi)
$$

This is a unit-length arrow rotating anticlockwise at angular rate $\omega$ rad/s, starting at angle $\phi$ at $t=0$. Scale it by $V_m$ and you get an arrow of length $V_m$ doing the same rotation:

$$
V_m\,e^{j(\omega t + \phi)} = V_m\cos(\omega t + \phi) + j\,V_m\sin(\omega t + \phi)
$$

**The real part is exactly our canonical sinusoid:**

$$
v(t) = V_m\cos(\omega t + \phi) = \mathrm{Re}\!\left\{V_m\,e^{j(\omega t + \phi)}\right\}
$$

The imaginary part is a sinusoid too — the same shape, shifted by a quarter period — but the real signal we care about is only the real part. The imaginary axis is mathematical scaffolding: it lets us do all the algebra of rotation as ordinary complex multiplication, and we strip it off at the end by taking the real part.

### Factoring out the time dependence

Use $e^{j(a+b)} = e^{ja}\,e^{jb}$ to split the rotating arrow into a *static* part and a *spinning* part:

$$
V_m\,e^{j(\omega t + \phi)} = \underbrace{V_m\,e^{j\phi}}_{\text{the phasor }\mathbf{V}} \cdot \underbrace{e^{j\omega t}}_{\text{universal rotation}}
$$

Every sinusoid in a circuit operating at the same $\omega$ shares the spinning factor $e^{j\omega t}$. There's no information in it — it's the same for all of them. The information that distinguishes signals lives entirely in the static factor $V_m\,e^{j\phi}$, which we call the **phasor**:

$$
\boxed{\;\mathbf{V} = V_m\,e^{j\phi}\;}
$$

A complex number whose **magnitude is the peak amplitude** and whose **angle is the phase**. It is *not* a function of $t$ — it is a fixed point in the complex plane.

---

## 3. The two-way street — time domain ↔ phasor

Given a sinusoid, write down its phasor:

$$
v(t) = V_m \cos(\omega t + \phi) \quad\longrightarrow\quad \mathbf{V} = V_m\,e^{j\phi}
$$

Given a phasor and the frequency, recover the sinusoid:

$$
\mathbf{V} = V_m\,e^{j\phi} \quad\longrightarrow\quad v(t) = \mathrm{Re}\!\left\{\mathbf{V}\,e^{j\omega t}\right\} = V_m\cos(\omega t + \phi)
$$

The frequency $\omega$ is **not** stored in the phasor. That's the whole point of phasor analysis: at any given moment, every signal in the network has the same $\omega$, so we carry it around once (in our heads, or as a global constant) and never write it on individual variables.

If you ever need phasors for two different frequencies in the same problem, you must keep them in separate buckets and never add them — addition only makes sense between phasors at the same frequency.

**Sine vs cosine, again.** A signal handed to you as $v(t) = V_m \sin(\omega t + \alpha)$ has phasor $\mathbf{V} = V_m e^{j(\alpha - \pi/2)}$, not $V_m e^{j\alpha}$. Convert sines to cosines before phasorising. See concepts.md §2 of section 02.

### The inverse transform in detail — phasor → time-domain signal

The reverse direction deserves a closer look, because it's where students most often slip up.

The formula

$$
v(t) = \mathrm{Re}\!\left\{\mathbf{V}\,e^{j\omega t}\right\}
$$

is doing **two distinct things**, and it's worth separating them:

1. **Spin the phasor.** Multiply the static phasor $\mathbf{V} = V_m e^{j\phi}$ by the rotation factor $e^{j\omega t}$. This produces a complex-valued *function of time*:
   $$
   \mathbf{V}\,e^{j\omega t} = V_m\,e^{j(\omega t + \phi)} = V_m\cos(\omega t + \phi) + j\,V_m\sin(\omega t + \phi)
   $$
   Geometrically, this is the arrow $\mathbf{V}$ rotating anticlockwise at rate $\omega$ — at $t=0$ it sits at angle $\phi$ with length $V_m$, and it sweeps around the origin once per period.

2. **Project onto the real axis.** Take $\mathrm{Re}\{\cdot\}$ of the rotating arrow. The vertical (imaginary) component is mathematical scaffolding; only the horizontal (real) projection is the physical signal:
   $$
   \mathrm{Re}\!\left\{V_m\cos(\omega t + \phi) + j\,V_m\sin(\omega t + \phi)\right\} = V_m\cos(\omega t + \phi)
   $$

Picture it as a shadow: a rotating arrow casts a shadow on the real axis, and that shadow's position is $v(t)$.

**Two common mistakes worth flagging:**

- **Forgetting $\mathrm{Re}\{\cdot\}$.** Without it you're holding a complex-valued waveform $V_m\cos(\omega t + \phi) + j\,V_m\sin(\omega t + \phi)$, which is not a real voltage. The imaginary part is along for the ride and must be dropped at the end.
- **Putting $V_m$ inside the rotation factor.** It's $e^{j\omega t}$ alone, not $V_m\,e^{j\omega t}$. The amplitude $V_m$ is already inside the phasor $\mathbf{V}$; multiplying again would double-count it.

**You rarely need to actually do this step.** In a real power-flow calculation you almost never convert back to the time domain — the phasor itself is the answer (its magnitude is the RMS or peak voltage, its angle is the phase relative to the reference bus, and that's what every nameplate and meter reports). The inverse transform is useful when you want to plot a waveform, build intuition, or verify a result against time-domain SPICE. Most of section 04 onwards lives entirely in the phasor world.

---

## 4. Polar and rectangular form

A phasor is a complex number, which means it's a single point in the complex plane. Like any point in a plane, there are two natural ways to describe its location, and you'll use both.

Draw the complex plane: horizontal axis is the real part, vertical axis is the imaginary part. The phasor $\mathbf{V} = V_m\,e^{j\phi}$ is the arrow from the origin to a single point. That point can be specified in two ways:

```
      imag
        ↑
        │      • ← phasor V
        │     ╱│
        │   ╱  │  b = V_m sin φ
        │ ╱    │
        │╱  φ  │
   ─────┼──────┼───── real
        │  a = V_m cos φ
```

**Polar (magnitude and angle).** Describe the point by *how far from the origin* it is and *which direction* it lies in:

$$
\mathbf{V} = V_m\,e^{j\phi} \;\equiv\; V_m\angle\phi
$$

The notation $V_m\angle\phi$ is just shorthand for $V_m e^{j\phi}$ — it's read "$V_m$ at angle $\phi$" and saves writing exponentials. You read this form straight off any time-domain expression: $v(t) = 10\cos(\omega t - \pi/4)$ has phasor $10\angle(-\pi/4)$ without any calculation. $V_m$ is the peak amplitude; $\phi$ is the phase. Both quantities are *physical*.

**Rectangular (real and imaginary parts).** Describe the same point by its horizontal and vertical coordinates:

$$
\mathbf{V} = a + jb
$$

To convert from polar to rectangular, apply Euler's formula to $V_m e^{j\phi}$:

$$
\mathbf{V} = V_m\,e^{j\phi} = V_m(\cos\phi + j\sin\phi) = \underbrace{V_m\cos\phi}_{a} + j\underbrace{V_m\sin\phi}_{b}
$$

So $a = V_m\cos\phi$ and $b = V_m\sin\phi$ — these are just the horizontal and vertical projections of the polar arrow onto the two axes. The picture above shows the right-angled triangle formed by $a$, $b$, and the hypotenuse $V_m$.

To go the other way (rectangular to polar) use Pythagoras and inverse-tangent:

$$
V_m = \sqrt{a^2 + b^2}, \qquad \phi = \mathrm{atan2}(b, a)
$$

Use $\mathrm{atan2}(b, a)$, **not** $\arctan(b/a)$ — the latter throws away the sign of $a$ and silently turns a phasor in the third quadrant ($a<0,\,b<0$) into one in the first ($a>0,\,b>0$), because $\arctan$ only sees the ratio $b/a$ and a negative-over-negative looks identical to positive-over-positive. $\mathrm{atan2}$ takes the two components separately and gets the quadrant right.

> **Aside — what is $\mathrm{atan2}$?** A variant of arctangent that takes the numerator and denominator as **two separate arguments** instead of a single ratio. By seeing the signs of $b$ and $a$ individually it can place the angle in the correct quadrant of $(-\pi, \pi]$, where plain $\arctan$ can only return $(-\pi/2, \pi/2)$. Argument order is almost always *y first, x second* — Python's `math.atan2(b, a)`, NumPy's `np.arctan2(b, a)`, C's `atan2(b, a)` — matching the formula $\theta = \arctan(b/a)$ where $b$ is on top. When you already have a complex number, prefer `cmath.phase(z)` or `np.angle(z)`, which call $\mathrm{atan2}$ for you with the right arguments.

### Why two forms — they suit different operations

Both forms describe the same phasor, but each makes a different operation almost trivial.

**Addition is easy in rectangular form.** To add $\mathbf{V}_1 + \mathbf{V}_2$, add real parts and imaginary parts independently:

$$
(a_1 + jb_1) + (a_2 + jb_2) = (a_1 + a_2) + j(b_1 + b_2)
$$

Doing this in polar is awful — you'd have to expand both exponentials, sum them, and re-factorise.

**Multiplication is easy in polar form.** To multiply $\mathbf{V}_1 \cdot \mathbf{V}_2$, multiply magnitudes and *add* angles:

$$
(V_1 e^{j\phi_1})\cdot(V_2 e^{j\phi_2}) = V_1 V_2 \, e^{j(\phi_1 + \phi_2)}
$$

Doing this in rectangular is the FOIL expansion $(a_1+jb_1)(a_2+jb_2)$ with $j^2 = -1$ — possible, but slow and error-prone.

So in practice you keep phasors in whichever form is natural and convert when an operation calls for the other. Most computer tools handle both interchangeably: in Python a complex number is stored in rectangular form (`z.real`, `z.imag`), but `abs(z)` gives the magnitude and `cmath.phase(z)` gives the angle, and you can construct from polar with `cmath.rect(magnitude, angle)` or `magnitude * cmath.exp(1j * angle)`.

### The conversion at a glance

```
        polar form                                rectangular form
     ┌───────────────┐                          ┌───────────────┐
     │               │     a = V_m cos φ        │               │
     │   V_m ∠ φ     │   ──────────────────►    │    a + j b    │
     │      =        │     b = V_m sin φ        │      =        │
     │   V_m e^{jφ}  │                          │    (a, b)     │
     │               │   ◄──────────────────    │               │
     │               │     V_m = √(a² + b²)     │               │
     └───────────────┘     φ   = atan2(b, a)    └───────────────┘
```

Going **left → right** (polar to rectangular) is just Euler: project the polar arrow onto the horizontal and vertical axes with $\cos$ and $\sin$.
Going **right → left** (rectangular to polar) is Pythagoras for the length and $\mathrm{atan2}$ for the angle.

### Worked numerical example

Take $v(t) = 4\cos(\omega t + \pi/3)$.

- **Polar:** read straight off — $\mathbf{V} = 4\angle(\pi/3) = 4\,e^{j\pi/3}$.
- **Rectangular:** $a = 4\cos(\pi/3) = 4\cdot\tfrac{1}{2} = 2$, $b = 4\sin(\pi/3) = 4\cdot\tfrac{\sqrt{3}}{2} = 2\sqrt{3} \approx 3.464$. So $\mathbf{V} = 2 + j\,2\sqrt{3}$.

Sanity check by converting back: $V_m = \sqrt{4 + 12} = \sqrt{16} = 4$ ✓, $\phi = \mathrm{atan2}(2\sqrt{3}, 2) = \arctan(\sqrt{3}) = \pi/3$ ✓.

---

## 5. Phasor arithmetic — why sums of sinusoids become trivial

Suppose $v_3(t) = v_1(t) + v_2(t)$, both at the same $\omega$. In time domain:

$$
v_3(t) = V_1\cos(\omega t + \phi_1) + V_2\cos(\omega t + \phi_2)
$$

§7 of section 02 showed this involves expanding both with the cosine-of-sum identity and collecting $\cos\omega t$ and $\sin\omega t$ terms. Now do it in the complex world. Each $\cos$ is a real part:

$$
v_3(t) = \mathrm{Re}\!\left\{V_1 e^{j(\omega t + \phi_1)}\right\} + \mathrm{Re}\!\left\{V_2 e^{j(\omega t + \phi_2)}\right\}
$$

$\mathrm{Re}\{\cdot\}$ is a linear operation — sum of real parts equals real part of the sum:

$$
v_3(t) = \mathrm{Re}\!\left\{V_1 e^{j(\omega t + \phi_1)} + V_2 e^{j(\omega t + \phi_2)}\right\}
$$

Factor out the common $e^{j\omega t}$:

$$
v_3(t) = \mathrm{Re}\!\left\{\big(\underbrace{V_1 e^{j\phi_1}}_{\mathbf{V}_1} + \underbrace{V_2 e^{j\phi_2}}_{\mathbf{V}_2}\big)\,e^{j\omega t}\right\}
$$

But the thing inside $\mathrm{Re}\{\cdot\}$ is the same shape as the inverse phasor transform from §3, applied to whatever $\mathbf{V}_1 + \mathbf{V}_2$ is. So **the phasor of the sum is the sum of the phasors:**

$$
\boxed{\;\mathbf{V}_3 = \mathbf{V}_1 + \mathbf{V}_2\;}
$$

That's the second of our three required properties from §1, and it falls out cleanly from linearity of $\mathrm{Re}\{\cdot\}$ — no trig identities required.

### Worked example

Add $v_1(t) = 3\cos(\omega t)$ and $v_2(t) = 4\cos(\omega t + \pi/2)$.

- Phasors: $\mathbf{V}_1 = 3\,e^{j0} = 3 + 0j$, $\mathbf{V}_2 = 4\,e^{j\pi/2} = 0 + 4j$.
- Sum (rectangular): $\mathbf{V}_3 = 3 + 4j$.
- Convert to polar: $V_3 = \sqrt{9 + 16} = 5$, $\phi_3 = \mathrm{atan2}(4, 3) \approx 0.927$ rad ($\approx 53.13°$).
- Therefore $v_3(t) = 5\cos(\omega t + 0.927)$.

The Pythagorean shape is no accident: $\cos\omega t$ and $\cos(\omega t + \pi/2) = -\sin\omega t$ are orthogonal in the same sense the DC and AC components were in section 02 §5 — and we get the same right-triangle behaviour for the magnitude.

---

## 6. The full operations catalogue

Every linear operation on a sinusoid corresponds to a simple operation on its phasor. The full catalogue below is worth committing to memory — every section from 04 onwards is built out of these moves, nothing else.

| # | Time-domain operation | Phasor operation | What it does geometrically | Where it shows up in power | Special case of |
|---|-----------------------|------------------|----------------------------|-----------------------------|-----------------|
| 1 | Add two signals $v_1 + v_2$ | $\mathbf{V}_1 + \mathbf{V}_2$ (rectangular: add real and imag parts) | Tip-to-tail vector addition in the complex plane | KCL at a bus (currents sum to zero); KVL around a loop (voltages sum to zero) | — (own operation) |
| 2 | Negate the signal $-v$ | $-\mathbf{V}$ | $180°$ rotation (equivalent to a $\pi$ phase shift) | Passive sign convention flips when you reverse a current direction | row 4 with $\Delta\phi = \pi$ |
| 3 | Multiply by a real constant $k$ | $k\,\mathbf{V}$ | Stretch (or shrink, if $\|k\|<1$) by factor $k$, same direction | Transformer turns-ratio scaling (real); op-amp gain | row 7 with $\alpha = 0$ |
| 4 | Phase shift by $\Delta\phi$ | $\mathbf{V}\,e^{j\Delta\phi}$ | Rotate by $\Delta\phi$ (anticlockwise if $\Delta\phi>0$); magnitude unchanged | Pure time delay; transmission-line phase shift | row 7 with $\|c\| = 1$ |
| 5 | Multiply by $j$ | $j\,\mathbf{V}$ | Rotate by $+\pi/2$ (anticlockwise); magnitude unchanged | Inductor voltage leads its current by exactly $90°$ | row 4 with $\Delta\phi = +\pi/2$ |
| 6 | Multiply by $-j$ | $-j\,\mathbf{V}$ | Rotate by $-\pi/2$ (clockwise); magnitude unchanged | Capacitor voltage lags its current by exactly $90°$ | row 4 with $\Delta\phi = -\pi/2$ |
| 7 | Multiply by a complex constant $c$ | $c\,\mathbf{V}$ | Stretch by $\|c\|$ **and** rotate by $\angle c$ — simultaneously | The single most important operation: this is what an impedance $Z$ does in $\mathbf{V} = Z\,\mathbf{I}$ | **master operation** |
| 8 | Differentiate: $dv/dt$ | $j\omega\,\mathbf{V}$ | Scale by $\omega$ and rotate by $+\pi/2$ | Inductors and capacitors — see §7 for the full derivation | row 7 with $c = j\omega$ |
| 9 | Integrate: $\int v\,dt$ | $\mathbf{V}/(j\omega) = -j\,\mathbf{V}/\omega$ | Scale by $1/\omega$ and rotate by $-\pi/2$ | Capacitor current → voltage relation; equivalent to row 8 in reverse | row 7 with $c = 1/(j\omega)$ |
| 10 | Take complex conjugate (preview only) | $\mathbf{V}^* = a - jb$ | Reflect across the real axis (negate the phase) | Complex power $S = \mathbf{V}\,\mathbf{I}^*$ — appears in section 05 | — (own operation) |
| 11 | Recover the real signal $v(t)$ | $\mathrm{Re}\{\mathbf{V}\,e^{j\omega t}\}$ | Project the rotating arrow onto the real axis at each instant | Only needed when you want to inspect a waveform; the algebra of analysis lives entirely in phasors | — (own operation) |

The "Special case of" column makes the hierarchy explicit: row 7 (multiplying by a complex constant) is the **master operation**, with rows 3, 4, 8, 9 as direct specialisations, and rows 2, 5, 6 as further specialisations of row 4. Only three operations in the table are genuinely independent — row 1 (addition), row 7 (complex multiply), and rows 10/11 (administrative: conjugation and the inverse transform). Everything else is just the same complex multiply with different choices of $c$.

**A subtlety with rows 8 and 9.** Calling differentiation and integration "special cases of row 7" is true in the **phasor column** but not in the **time-domain column**. Differentiation is a calculus operator, not a multiplication — you can't literally multiply a real time-domain voltage by $j\omega$. The fact that, *for a single-frequency sinusoid*, applying $d/dt$ produces exactly the same phasor as multiplying by $j\omega$ is the central insight of phasor analysis. It's not a definition; it's a derived equivalence, and §7 below proves it. That collapse — calculus into algebra — is what puts rows 8 and 9 under row 7's umbrella, and it's the entire reason the rest of this course is tractable.

### Multiplying by a complex constant — the master operation

Take any phasor $\mathbf{V}$ and any complex constant $c$. In polar form let
$\mathbf{V} = V_m\,e^{j\phi}$ and $c = \|c\|\,e^{j\alpha}$. Then

$$
c\,\mathbf{V} \;=\; \|c\|\,e^{j\alpha} \cdot V_m\,e^{j\phi} \;=\; \underbrace{\|c\|\,V_m}_{\text{magnitudes multiply}}\;\cdot\;e^{j\underbrace{(\alpha + \phi)}_{\text{angles add}}}
$$

So complex multiplication does **two things at once**: it scales the magnitude (by $\|c\|$) and it rotates the angle (by $\alpha$). These are the two operations a power network actually performs on a signal — gain and phase shift. Wrapping them into a single complex multiply is *the* reason phasor analysis is so much cleaner than time-domain analysis.

Reading off the table:

- $c = k$ (real, $\alpha = 0$): pure scale, no rotation — row 3.
- $c = e^{j\Delta\phi}$ ($\|c\| = 1$): pure rotation, no scale — row 4.
- $c = j$ ($\|c\|=1$, $\alpha = +\pi/2$): pure $+90°$ rotation — row 5.
- $c = -j$ ($\|c\|=1$, $\alpha = -\pi/2$): pure $-90°$ rotation — row 6.
- $c = -1$ ($\|c\| = 1$, $\alpha = \pi$): pure $180°$ rotation — row 2 (negation).
- $c = j\omega$: scale by $\omega$, rotate $+90°$ — row 8 (differentiation).
- $c = Z = R + jX$ (a general impedance): scale by $\|Z\| = \sqrt{R^2 + X^2}$, rotate by $\arctan(X/R)$. This is what section 04 will spend its time on.

**Doing it in rectangular form** uses the usual FOIL expansion with $j^2 = -1$:

$$
(c_r + j\,c_i)(a + j\,b) \;=\; (c_r a - c_i b) \;+\; j(c_r b + c_i a)
$$

This is what Python does under the hood when you write `c * V` with two complex numbers. Slower to do by hand than polar, but useful when both operands are already in rectangular form.

### Worked example — complex multiplication

A current phasor $\mathbf{I} = 2\angle 0 = 2 + 0j$ amps flows through an impedance $Z = 3 + 4j$ ohms (which in polar form is $5\angle(\arctan(4/3)) \approx 5\angle 0.927$). What's the voltage phasor $\mathbf{V} = Z\,\mathbf{I}$?

- **Polar:** multiply magnitudes, add angles. $\mathbf{V} = (5)(2)\angle(0.927 + 0) = 10\angle 0.927$.
- **Rectangular:** $(3+4j)(2+0j) = 6 + 8j$.
- Cross-check: $\sqrt{6^2 + 8^2} = 10$ ✓, $\mathrm{atan2}(8, 6) \approx 0.927$ ✓.

Geometrically: the current arrow of length 2 along the real axis becomes a voltage arrow of length 10 rotated $\approx 53°$ anticlockwise. The impedance has *amplified* the signal by 5 and *delayed* its phase by $\arctan(4/3)$. One complex multiply, two effects.

---

## 7. The derivative-as-multiplication trick

This is the property that makes section 04 (impedance) possible at all. Take a sinusoid and differentiate it:

$$
v(t) = V_m\cos(\omega t + \phi) \;\Longrightarrow\; \frac{dv}{dt} = -\omega V_m\sin(\omega t + \phi) = \omega V_m\cos(\omega t + \phi + \tfrac{\pi}{2})
$$

So the derivative is another sinusoid at the same $\omega$, with amplitude scaled by $\omega$ and phase advanced by $\pi/2$. In phasor land, that's exactly what multiplication by $j\omega$ does (§6):

$$
v(t) \leftrightarrow \mathbf{V} \quad\Longrightarrow\quad \frac{dv}{dt} \leftrightarrow j\omega\mathbf{V}
$$

You can derive this more directly. We have $v(t) = \mathrm{Re}\{\mathbf{V}\,e^{j\omega t}\}$. Take $d/dt$ inside the $\mathrm{Re}\{\}$ (legal because $\mathrm{Re}\{\cdot\}$ is linear and $\mathbf{V}$ is a constant in $t$):

$$
\frac{dv}{dt} = \mathrm{Re}\!\left\{\mathbf{V}\,\frac{d}{dt}e^{j\omega t}\right\} = \mathrm{Re}\!\left\{(j\omega\mathbf{V})\,e^{j\omega t}\right\}
$$

That is the inverse transform of the phasor $j\omega\mathbf{V}$. So:

$$
\boxed{\;\frac{d}{dt} \;\longleftrightarrow\; \text{multiply by } j\omega\;}
$$

Integration, by the same argument, is multiplication by $1/(j\omega)$.

This is the punchline of phasor analysis. Differential equations from KVL/KCL with inductors and capacitors — which are honestly painful in the time domain — turn into ordinary algebraic equations in the complex plane. Section 04 spends its time taking $v_L = L\,di/dt$ and $i_C = C\,dv/dt$ and converting them into $\mathbf{V} = (j\omega L)\mathbf{I}$ and $\mathbf{V} = \tfrac{1}{j\omega C}\mathbf{I}$, giving each component an algebraic *impedance*. The whole calculus disappears.

---

## 8. Phasor diagrams

A phasor diagram is just an Argand diagram of one or more phasors at a single instant. Each phasor is drawn as an arrow from the origin; magnitudes are arrow lengths, phases are angles from the positive real axis.

Some conventions you'll see:

- **A reference phasor on the real axis.** Phase is relative — you can rotate everything together without changing any physics. So one signal is usually drawn along the positive real axis (typically a generator voltage or a bus voltage you've nominated as the reference), and everyone else's angle is measured from that.
- **Anticlockwise = leading.** A phasor drawn 30° anticlockwise from another *leads* it by 30°, because at $t=0$ its position is already where the other will be 30°/ω seconds later.
- **Phasor sums by tip-to-tail.** Just like vector addition. The diagonal of the parallelogram is the sum.

Phasor diagrams are still used as a primary sketching tool in power engineering — for visualising load flow at a bus, the effect of a capacitor bank on power factor, or the phase relationship between a generator's terminal voltage and its EMF. Spend time looking at them and they become an intuition you can carry without doing arithmetic.

---

## 9. Two conventions — peak vs RMS phasors

Power engineers use **two** common phasor magnitudes and you should know that both exist:

- **Peak-magnitude phasor** (what this course uses): $\mathbf{V} = V_m\,e^{j\phi}$. The magnitude is the peak amplitude $V_m$. The inverse transform is $v(t) = \mathrm{Re}\{\mathbf{V}\,e^{j\omega t}\}$ exactly as written above.
- **RMS-magnitude phasor**: $\tilde{\mathbf{V}} = (V_m/\sqrt{2})\,e^{j\phi}$. The magnitude is the RMS value. The inverse transform picks up an extra $\sqrt{2}$: $v(t) = \mathrm{Re}\{\sqrt{2}\,\tilde{\mathbf{V}}\,e^{j\omega t}\}$.

The math is identical — every phasor identity (addition, $j\omega$ derivative, impedance, etc.) works without modification — because both conventions scale every phasor by the same factor. The choice only matters when you're going back to a time-domain peak value or computing power (where the $\sqrt{2}$ appears explicitly).

**Power engineering universally uses RMS-magnitude phasors.** A bus voltage of "1.0 pu" on an 11 kV nominal system means 11 kV RMS line-to-line — never peak. We'll start with peak-magnitude phasors in this section and the next because they make the connection to $v(t) = V_m\cos(\omega t + \phi)$ obvious, then switch to RMS when we reach complex power in section 05. From then on **phasor magnitude = RMS** for the rest of the course, matching every textbook and tool you'll meet.

---

## 10. Phase reference is a choice

A phasor's angle is meaningful only **relative to some reference**. Shifting the origin of time (or, equivalently, rotating all phasors by the same angle) changes every phase by the same amount but changes no physics — every phase *difference*, every magnitude, every power flow is unchanged.

In a multi-bus power flow problem you'll pick one bus (the slack bus) and declare its voltage phasor to lie on the positive real axis: $\mathbf{V}_\text{slack} = |V|\angle 0$. Every other bus's voltage and current phasor is then measured relative to that. This is purely a coordinate choice, but it pins down a unique solution to what would otherwise be an arithmetic problem with a one-parameter family of valid answers.

You can verify this freedom yourself: pick any phasor problem, multiply *every* phasor by $e^{j\theta_0}$ for some fixed $\theta_0$, redo the arithmetic, and convert back to time domain. Every signal will be the same as before, just delayed by $-\theta_0/\omega$ seconds — a uniform shift in the time origin.

---

## 11. What's next

Section 04 takes a single resistor, inductor, and capacitor in turn. For each:

1. Write down the constitutive equation in time domain ($v = iR$; $v_L = L\,di/dt$; $i_C = C\,dv/dt$).
2. Assume a sinusoidal current $i(t) = I_m\cos(\omega t + \phi)$ and ask what $v(t)$ is.
3. Phasorise both sides using §7's derivative rule.
4. Read off the ratio $\mathbf{V}/\mathbf{I}$ as a complex number — the **impedance** $Z$.

You'll get $Z_R = R$, $Z_L = j\omega L$, $Z_C = 1/(j\omega C)$. Three components, each represented by a single complex number that depends on frequency. From there, KVL and KCL go through with phasors and impedances exactly as they did with voltages, currents, and resistances in section 01, and you have the machinery to solve any linear AC circuit at a single frequency without ever writing $\cos$ again.
