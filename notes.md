# Section 01 — Notes

Your scratchpad. Write whatever you want here as you work through the section — questions, things that confused you, "aha" moments, links to outside reading. We'll refer back to this when planning later sections.

---

Define **conductance** $G = 1/R$ (units: siemens, $S$). 

We use conductance as it makes the sum of $I$s linear at each node:

$$
V = IR \;\Rightarrow\; I = V/R = GV
$$

What we are fundamentally doing with power flow analysis is doing nodal analysis to ensure sums of current at each node add to zero. This uses Kirchoffs Current Law (KCL). By doing this we can calculate the voltage at each node (relative to some reference node).

We build a matrix where each row is all the nodal flows into a node (based on voltage delta between nodes) and set these equal to any non-nodal flows (current injection or withdrawal).

$$
\underbrace{\begin{bmatrix}
G_a + G_c & -G_a & -G_c \\
-G_a & G_a + G_b & -G_b \\
-G_c & -G_b & G_b + G_c
\end{bmatrix}}_{\displaystyle \mathbf{G}}
\;
\underbrace{\begin{bmatrix} V_0 \\ V_1 \\ V_2 \end{bmatrix}}_{\displaystyle \mathbf{v}}
=
\underbrace{\begin{bmatrix} i_0 \\ i_1 \\ i_2 \end{bmatrix}}_{\displaystyle \mathbf{i}}
$$


# Section 02 — Notes
The most important thing here is that we can represent AC as sinusoids. Another way of writing a sinusoid is usng Euler:

$$
e^{j\omega t} = \cos(\omega t) + j\sin(\omega t)
$$

We could choose to take the real or imaginary part of Euler to represent our real-world signal, but convention dictates we take the real part.

So 
$$
v(t) = V_m \cos(\omega t + \phi)
$$

The most important thing we find from maths is that adding two sinusoids of the same frequency results in a sinusoid of the same frequency. That means we can use phasors and drop the sinusoids.


# Section 03 — Notes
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

THIS IS THE SUPER SMART BIT. WE FACTOR OUT THE ROTATING BIT AND JUST KEEP THE PHASOR!

Use $e^{j(a+b)} = e^{ja}\,e^{jb}$ to split the rotating arrow into a *static* part and a *spinning* part:

$$
V_m\,e^{j(\omega t + \phi)} = \underbrace{V_m\,e^{j\phi}}_{\text{the phasor }\mathbf{V}} \cdot \underbrace{e^{j\omega t}}_{\text{universal rotation}}
$$

Every sinusoid in a circuit operating at the same $\omega$ shares the spinning factor $e^{j\omega t}$. There's no information in it — it's the same for all of them. The information that distinguishes signals lives entirely in the static factor $V_m\,e^{j\phi}$, which we call the **phasor**:

$$
\boxed{\;\mathbf{V} = V_m\,e^{j\phi}\;}
$$

A complex number whose **magnitude is the peak amplitude** and whose **angle is the phase**. It is *not* a function of $t$ — it is a fixed point in the complex plane.

## 3. The two-way street — time domain ↔ phasor

Given a sinusoid, write down its phasor:

$$
v(t) = V_m \cos(\omega t + \phi) \quad\longrightarrow\quad \mathbf{V} = V_m\,e^{j\phi}
$$

Given a phasor and the frequency, recover the sinusoid:

$$
\mathbf{V} = V_m\,e^{j\phi} \quad\longrightarrow\quad v(t) = \mathrm{Re}\!\left\{\mathbf{V}\,e^{j\omega t}\right\} = V_m\cos(\omega t + \phi)
$$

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


## Logic summary so far

1. All AC can be described as a sinusoid $v(t) = V_m \cos(\omega t + \phi)$.
2. $V_m$ is the peak amplitude, $\omega$ is the angular frequency, $\phi$ is the phase shift from a "plain" cosine (positive $\phi$ means the signal *leads* — its peak arrives earlier).
3. We can use Euler's formula to describe $v(t)$ as the real part of a complex exponential: $v(t) = \mathrm{Re}\{V_m\,e^{j(\omega t + \phi)}\}$.
4. That complex exponential factorises as $V_m\,e^{j(\omega t + \phi)} = \underbrace{V_m\,e^{j\phi}}_{\text{phasor }\mathbf{V}} \cdot \underbrace{e^{j\omega t}}_{\text{rotation}}$. Notice $V_m$ appears **once**, and the rotation factor is just $e^{j\omega t}$ (no amplitude). When every signal in the circuit shares the same $\omega$, the rotation factor is common to all of them and falls out of the algebra — we only carry the phasor $\mathbf{V}$.
5. Phasors have great properties for adding, subtracting, differentiating, and integrating — which lends them to AC analysis, where we need to do a lot of this because of the $L\,di/dt$ and $C\,dv/dt$ equations of inductors and capacitors. Critically, **differentiation collapses to multiplication by $j\omega$** on the phasor, turning calculus into algebra.
6. You can manipulate phasors in either polar form ($V_m \angle \phi$, good for multiplication) or rectangular form ($a + jb$, good for addition). Convert between them as the operation demands.
7. To recover the time-domain signal from a final phasor $\mathbf{V}$: multiply by $e^{j\omega t}$ (to put the rotation back in) and take the real part — $v(t) = \mathrm{Re}\{\mathbf{V}\,e^{j\omega t}\}$. In practice you rarely do this — the phasor itself is the answer; only invert when you want to plot a waveform or sanity-check against SPICE.