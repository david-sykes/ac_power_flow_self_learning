# Section 02 — AC Sinusoids

> **Why this section, before anything AC.** Every signal in this course from here on is a sinusoid (or a sum of them). Phasors, impedance, complex power, the AC power-flow equations — all of it is just sinusoidal algebra with the time-axis hidden. Spending time now on the four numbers that describe a sinusoid (amplitude, frequency, phase, and the RMS that bridges to power) means the next four sections introduce no new signals, only new ways to *manipulate* the ones you already understand.

This section deals **only with signals** — no components yet. R, L, C arrive in section 04.

---

## 1. Why sinusoids — three reasons

**1. Generators produce them.** A coil rotating at constant angular velocity in a uniform magnetic field induces a voltage $v(t) = V_m \cos(\omega t)$ by Faraday's law. Mains is sinusoidal because that's what spinning machines emit, not because anyone designed it to be tidy.

**2. Linear circuits preserve frequency.** If you feed a sinusoid at frequency $\omega$ into any circuit built from resistors, inductors, capacitors and linear sources, every voltage and current in the network is *also* a sinusoid at $\omega$ — possibly with a different amplitude and phase, but the same frequency. (You'll prove this in section 04.) That fact is what makes phasor analysis possible: the frequency is fixed, so we only need to track amplitude and phase.

**3. Anything periodic is a sum of sinusoids.** Fourier's result: any periodic waveform decomposes into a sum of sinusoids at integer multiples of the fundamental frequency. So once you understand a single sinusoid, you understand any periodic signal by superposition.

---

## 2. The canonical form

Every sinusoid we'll write in this course takes this form:

$$
v(t) = V_m \cos(\omega t + \phi)
$$

Four quantities:

| Symbol  | Name                | Units             | Meaning                                                            |
|---------|---------------------|-------------------|--------------------------------------------------------------------|
| $V_m$   | amplitude / peak    | volts (V)         | The maximum instantaneous value.                                   |
| $\omega$| angular frequency   | radians / second  | How fast the argument of $\cos$ advances.                          |
| $f$     | frequency           | hertz (Hz)        | Cycles per second. Related to $\omega$ by $\omega = 2\pi f$.        |
| $T$     | period              | seconds           | One full cycle: $T = 1/f = 2\pi/\omega$.                            |
| $\phi$  | phase               | radians           | Offset at $t=0$: $v(0) = V_m \cos\phi$.                             |

### Cosine, not sine — a convention you must commit to

A pure oscillation can be written equally well with sine or cosine — they differ only by a constant phase shift. So why pick one?

The answer comes from Euler's formula, which we'll lean on heavily in section 03:

$$
e^{j\omega t} = \cos(\omega t) + j\sin(\omega t)
$$

The complex exponential $e^{j\omega t}$ rotates around the unit circle in the complex plane at angular rate $\omega$. **Cosine is its real part, sine is its imaginary part.** A real-world sinusoid is then either

$$
v(t) = \text{Re}\{V_m e^{j(\omega t + \phi)}\} \;=\; V_m \cos(\omega t + \phi)
\qquad\text{or}\qquad
v(t) = \text{Im}\{V_m e^{j(\omega t + \phi)}\} \;=\; V_m \sin(\omega t + \phi)
$$

— both are valid, but you must pick one and stick with it, because phasor magnitudes and phases are defined relative to that choice. **Power engineering universally picks the real-part convention**, so we'll do the same. Once you commit:

- **Phasor** $\mathbf{V} = V_m e^{j\phi}$ (a complex number) ↔ time signal $v(t) = \text{Re}\{\mathbf{V} \cdot e^{j\omega t}\}$.
- The $j\sin$ part of $e^{j\omega t}$ is along for the ride mathematically but never appears in the physical signal.

If you mix sine and cosine half-way through a problem, every phase you compute will be off by $\pi/2$ and nothing will reconcile. Be religious about it.

**Converting sine to cosine.** If someone hands you a signal written as a sine, rewrite it before doing anything else. Two equivalent forms — pick whichever you find easier to remember:

$$
\sin\theta = \cos\!\left(\theta - \tfrac{\pi}{2}\right) \qquad\text{or}\qquad \sin\theta = \cos\!\left(\tfrac{\pi}{2} - \theta\right)
$$

The first is the one to internalise — it says "a sine is a cosine that started a quarter-period earlier" (i.e. with phase $-\pi/2$). So:

$$
V_m \sin(\omega t + \alpha) \;=\; V_m \cos\!\left(\omega t + \alpha - \tfrac{\pi}{2}\right)
$$

A pure $\sin(\omega t)$ is just our canonical form with $\phi = -\pi/2$.

**Sanity check.** At $t = 0$: $\sin(0) = 0$ and $\cos(-\pi/2) = 0$. ✓ At $\omega t = \pi/2$: $\sin(\pi/2) = 1$ and $\cos(\pi/2 - \pi/2) = \cos 0 = 1$. ✓

### Plotting it

Sketch on paper before you write code. Pick $V_m = 1$, $\omega = 2\pi$ rad/s (so $T = 1$ s), $\phi = 0$. The curve starts at $v(0) = 1$, crosses zero at $t = 0.25$ s, hits $-1$ at $t = 0.5$ s, and returns to 1 at $t = 1$ s. Now change $\phi$ to $+\pi/2$ — the whole curve shifts **left** by a quarter period (you reach the peak *earlier*), because $\cos(\omega t + \pi/2) = \cos(\omega(t + T/4))$.

**Positive $\phi$ shifts a sinusoid earlier in time** (leftward on the plot). This will trip you up at least once.

---

## 3. Phase difference — lead and lag

Two sinusoids at the **same frequency**:

$$
v_1(t) = V_1 \cos(\omega t + \phi_1), \qquad v_2(t) = V_2 \cos(\omega t + \phi_2)
$$

Their **phase difference** is $\Delta\phi = \phi_1 - \phi_2$.

- If $\Delta\phi > 0$, then $v_1$ **leads** $v_2$: $v_1$'s peak arrives $\Delta\phi/\omega$ seconds earlier than $v_2$'s.
- If $\Delta\phi < 0$, then $v_1$ **lags** $v_2$ by $|\Delta\phi|$.
- $\Delta\phi$ is conventionally reduced to $(-\pi, \pi]$ — a 350° lead is more naturally described as a 10° lag.

Phase only makes sense **between signals at the same frequency**. The absolute $\phi$ of one signal in isolation depends on where you put $t=0$, which is arbitrary. Phase *differences* are coordinate-free and physical.

---

## 4. RMS — from definition to $V_m/\sqrt{2}$

Suppose you wanted a single scalar summary of a sinusoid's "size," chosen so it predicts the same power dissipation in a resistor as an equivalent DC source. Call that scalar the **root mean square (RMS)** value:

$$
V_\text{rms} \;\equiv\; \sqrt{\frac{1}{T} \int_0^T v(t)^2 \, dt}
$$

Read it backwards: take the signal, **square** it (mean-square is always non-negative), **average** over one period, then **square-root** back to volts.

Now derive it for $v(t) = V_m \cos(\omega t)$:

$$
V_\text{rms}^2 = \frac{1}{T} \int_0^T V_m^2 \cos^2(\omega t) \, dt
$$

Use the identity $\cos^2\theta = \tfrac{1}{2}(1 + \cos 2\theta)$:

$$
V_\text{rms}^2 = \frac{V_m^2}{T} \int_0^T \frac{1 + \cos(2\omega t)}{2} \, dt
\;=\; \frac{V_m^2}{2T} \left[ \int_0^T 1\,dt + \underbrace{\int_0^T \cos(2\omega t)\,dt}_{=\,0\text{ over a full period}} \right]
\;=\; \frac{V_m^2}{2}
$$

Therefore:

$$
\boxed{V_\text{rms} = \frac{V_m}{\sqrt{2}} \;\approx\; 0.7071 \, V_m}
$$

A few things to note:

- The $\sqrt{2}$ factor is **specific to a pure sinusoid**. A square wave's $V_\text{rms}$ equals its $V_m$. A sawtooth gives $V_m/\sqrt{3}$. Don't memorise $\sqrt{2}$ as a universal law — it falls out of the integral of $\cos^2$.
- The phase $\phi$ doesn't appear. Shifting a sinusoid in time doesn't change its RMS.

---

## 5. Analytical RMS for compound signals — the DC + AC case

What if the signal isn't a pure cosine? A common case is a sinusoid riding on top of a DC offset:

$$
v(t) = V_\text{dc} + V_m \cos(\omega t + \phi)
$$

You might guess $V_\text{rms} = V_\text{dc} + V_m/\sqrt{2}$, treating the DC and AC contributions as adding up. **That's wrong**, and the reason it's wrong is the whole point of this section. RMS isn't an average of the signal — it's the square root of the average of the *squared* signal, and squaring is non-linear.

### Step 1 — square the signal

$$
v(t)^2 = \big(V_\text{dc} + V_m\cos(\omega t + \phi)\big)^2
\;=\; V_\text{dc}^2 \;+\; 2 V_\text{dc} V_m \cos(\omega t + \phi) \;+\; V_m^2 \cos^2(\omega t + \phi)
$$

Three terms. Notice what they are: a constant, a sinusoid at $\omega$, and (after applying $\cos^2\theta = \tfrac{1}{2}(1+\cos 2\theta)$ as before) a constant plus a sinusoid at $2\omega$.

### Step 2 — average over one period

The mean of each piece, computed over a full period $T$:

| Term                                                                       | Mean over a period           | Why                                                       |
|----------------------------------------------------------------------------|------------------------------|-----------------------------------------------------------|
| $V_\text{dc}^2$                                                            | $V_\text{dc}^2$              | A constant equals its own mean.                           |
| $2 V_\text{dc} V_m \cos(\omega t + \phi)$                                   | $0$                          | A pure cosine over a full period averages to zero.        |
| $V_m^2 \cos^2(\omega t + \phi) = \tfrac{V_m^2}{2}\big(1 + \cos(2\omega t + 2\phi)\big)$ | $\tfrac{V_m^2}{2}$ | The constant half stays; the $2\omega$ cosine averages to zero. |

The middle term — the **cross term** — vanishes. This is the key step, and it's worth pausing on: it's *why* the DC and AC contributions don't interfere with each other in the RMS calculation.

Summing the surviving terms:

$$
\overline{v^2} \;=\; V_\text{dc}^2 + \frac{V_m^2}{2}
$$

### Step 3 — square-root

$$
\boxed{V_\text{rms} \;=\; \sqrt{V_\text{dc}^2 + \frac{V_m^2}{2}}}
$$

The phase $\phi$ still doesn't appear. Shifting either component in time leaves the RMS unchanged.

### Why it's Pythagorean, not additive

The general pattern: when you have two signal components whose product **averages to zero over a period**, they're called **orthogonal** (a function-space analogue of perpendicular vectors), and their RMS values combine like the legs of a right triangle:

$$
V_\text{rms}^2 = V_\text{1,rms}^2 + V_\text{2,rms}^2 \quad\text{(when components are orthogonal)}
$$

This is exactly Pythagoras. A constant $V_\text{dc}$ and a pure cosine are orthogonal because $\int_0^T V_\text{dc}\cdot V_m\cos(\omega t + \phi)\,dt = 0$. So their RMS contributions combine in quadrature, not linearly.

A concrete sanity check. With $V_\text{dc} = 3$ and $V_m = 4$:

- Wrong (linear add): $3 + 4/\sqrt{2} \approx 5.83$ V
- Right (Pythagorean): $\sqrt{9 + 8} = \sqrt{17} \approx 4.12$ V

The Pythagorean answer is **smaller** than the linear sum, because during part of every cycle the AC swing partially cancels the DC level, dragging the squared values down. Squaring captures that interaction; linear addition can't.

### The general recipe

For *any* signal that you can write as a sum of orthogonal components — DC plus AC, or AC at different harmonic frequencies, or a fundamental plus its third harmonic, etc. — the RMS is:

$$
V_\text{rms} = \sqrt{\sum_k V_{k,\text{rms}}^2}
$$

Each $V_{k,\text{rms}}$ is computed in isolation, then they're combined in quadrature. This is exactly the structure that lets a 230 V RMS mains supply with some harmonic distortion have its "total RMS" computed cleanly from a Fourier decomposition — every harmonic contributes a separate squared term, and they all add up under the square root. We'll lean on this in later sections.

---

## 6. Why RMS matters — average power into a resistor

Drop $v(t) = V_m\cos(\omega t)$ across a resistor $R$. The instantaneous power is

$$
p(t) = \frac{v(t)^2}{R} = \frac{V_m^2}{R} \cos^2(\omega t)
$$

— always non-negative (the resistor heats either way), oscillating at $2\omega$. Average over a period:

$$
P_\text{avg} = \frac{1}{T} \int_0^T \frac{v(t)^2}{R} \, dt = \frac{1}{R} \cdot V_\text{rms}^2 = \frac{V_m^2}{2R}
$$

Compare to a DC source delivering the **same** average power:

$$
P_\text{DC} = \frac{V_\text{DC}^2}{R} \quad\Rightarrow\quad V_\text{DC} = V_\text{rms}
$$

**So $V_\text{rms}$ is the DC-equivalent voltage for resistive heating.** "UK mains is 230 V RMS" means a 230 V battery would heat the same resistor at the same rate. The actual instantaneous voltage swings between $\pm 325.3$ V — you'd never describe mains by its peak, because nothing about the peak is useful for power.

This is why every transformer plate, generator nameplate, and breaker rating in the power industry is stated in RMS by default.

---

## 7. Adding two same-frequency sinusoids — the seed of phasors

Take two sinusoids at the same $\omega$:

$$
v(t) = A\cos(\omega t + \alpha) + B\cos(\omega t + \beta)
$$

Expand each with $\cos(x+y) = \cos x\cos y - \sin x \sin y$:

$$
v(t) = \big[A\cos\alpha + B\cos\beta\big]\cos\omega t - \big[A\sin\alpha + B\sin\beta\big]\sin\omega t
$$

Both bracketed quantities are just numbers — they don't depend on $t$. Call them $C$ and $-S$:

$$
v(t) = C\cos\omega t - S\sin\omega t = R\cos(\omega t + \theta)
$$

where $R = \sqrt{C^2 + S^2}$ and $\theta = \arctan2(S, C)$.

**The sum of two same-frequency sinusoids is another sinusoid at the same frequency**, with a new amplitude and phase. The frequency survives untouched. That's the property §1.2 promised.

But notice how messy that algebra was for just *two* signals. Imagine a 100-bus power network. This pain is exactly what phasors (section 03) eliminate: instead of carrying $\cos\omega t$ and $\sin\omega t$ around symbolically, you encode each sinusoid as **a single complex number** $V_m e^{j\phi}$, and addition becomes vector addition in the complex plane.

For now: just appreciate that a sinusoid is fully specified by **two numbers** — amplitude and phase — once the frequency is known.

---

## 8. Practical numbers

Worth burning into long-term memory, because they'll appear in every later exercise:

| Quantity              | UK / Europe                    | North America                  |
|-----------------------|--------------------------------|--------------------------------|
| Frequency $f$         | 50 Hz                          | 60 Hz                          |
| Angular frequency $\omega$ | $2\pi\cdot50 \approx 314.16$ rad/s | $2\pi\cdot60 \approx 376.99$ rad/s |
| Period $T$            | 20 ms                          | 16.67 ms                       |
| Nominal mains $V_\text{rms}$ | 230 V                    | 120 V                          |
| Nominal mains $V_m$   | $230\sqrt{2} \approx 325.3$ V | $120\sqrt{2} \approx 169.7$ V |

Transmission and distribution voltages are *line-to-line* RMS values that scale up from here — typical UK distribution feeders run at 11 kV line-to-line, transmission at 132/275/400 kV. All RMS, always.

---

## 9. What's next

In section 03 we turn each sinusoid $V_m\cos(\omega t + \phi)$ into a single complex number $\mathbf{V} = V_m e^{j\phi}$, and watch the awkward algebra of §6 collapse into ordinary complex arithmetic. The frequency-domain machinery you build there is what makes the rest of this course feasible.
