# Goryunov–Hawking Universe (`Euler-kernel v2.0`)

**A unified cosmological, kinematic, and thermodynamic model of a closed scale-free Universe without an external observer.**

*(Русская версия: [`README.md`](README.md))*

---

## Architecture: The Six-Contour Octahedron

The ecosystem is structured as a closed knowledge octahedron spanning 6 repositories, all unified by a single **12-level branch topology** (`00-singular-0` through `11-cosmos-288`):

```text
               [ Goryunov-Hawking-Universe ]
                  (Apex: Unified Synthesis)
                              │
        ┌──────────────┬──────┴──────┬──────────────┐
        ▼              ▼             ▼              ▼
  [ Mechanics ] [ Thermodynamics ] [ mc2-hv ] [ Information ]
  (Kinematics)    (Entropy Λ)    (Mass-Freq)    (Logic ∇)
        └──────────────┴──────┬──────┴──────────────┘
                              ▼
                       [ Philosophy ]
               (Base: Ontology without an
                   external observer)
```

### Core Repositories
- **[`Goryunov-Hawking-Universe`](https://github.com):** Cosmological synthesis, horizon limit $N = 287$ ($\Lambda \sim 10^{-120}$), unified simulation engine, and acoustic meander generator.
- **[`Mechanics`](https://github.com):** Kinematic devices, involute gear pairs (`z=21` / `z=24`), $\mathbb{Z}_7$ Geneva drives, and $PSL(2,7)$ symmetry (`168` / `504`).
- **[`Thermodynamics`](https://github.com):** Horizon thermodynamics, Bekenstein–Hawking entropy $S_{\text{holo}} = 1/\Lambda \sim 10^{120}$, and dissipation at singularity $\Omega$.
- **[`mc2-hv`](https://github.com):** Quantum-relativistic resonance ($E = mc^2 = h\nu$), coupling Fibonacci mass scales $F_n$ with $\mathbb{Z}_7$ orbital phase rotations $\iota(j) = e^{i\frac{2\pi j}{7}}$.
- **[`Information`](https://github.com):** Choice-cancellation operator $\nabla$, Hamming $(7,4)$ error-correcting codes, Leech lattice $\Lambda_{24}$, and holographic bit capacity.
- **[`Philosophy`](https://github.com):** Ontology of a closed observer-free system, Wheel Theory singularity $\Omega = 0/0$, freedom, and teleology.

---

## Mathematical Formalism (`Euler-kernel v2.0`)

1. **Choice-Cancellation Operator ($\nabla$):** An idempotent factor-operator mapping binary dichotomies $(A \lor B)$ to structural invariants without selection or superposition.
2. **Orbital Function ($\iota$) & Limit 7:** Inside each scale layer, $\iota(j) = e^{i\frac{2\pi j}{7}}$ for $0 \leq j < 7$. At the boundary $j = 7$, $\iota(7) = \Omega$, resetting phase and triggering a Fibonacci scale shift $T: F_n \to F_{n+1}$ ($|\det M| = 1$).
3. **Algebraic Wheel ($\mathcal{W}$):** Extension $\mathbb{C} \cup \{\infty, \Omega\}$, where $\Omega = 0/0$ acts as an absorbing nullity ($\Omega + x = \Omega$, $\Omega \cdot x = \Omega$).
4. **Symmetry Hierarchy (`21, 24 → 168 → 504`):**
   - $k_{21} = F_8 = 21$ (first Fibonacci node divisible by 7; discrete involutions).
   - $k_{24} = 24$ (Pisano modular synchronization period).
   - $G_{168} = \text{LCM}(21, 24) = 168 = |PSL(2, 7)|$.
   - $M_{504} = 21 \times 24 = 504 = 3 \times 168$.
5. **Cosmological Horizon ($N = 287 = 12 \times 24 - 1$):**
   $$\Lambda \sim \frac{1}{F_{287}^2} \sim 10^{-120}, \qquad S_{\text{grid}} = \ln(1/\Lambda) \propto N, \qquad S_{\text{holo}} = \frac{1}{\Lambda} \sim 10^{120}$$

---

## Quick Start

```bash
# Run the unified 6-contour simulation up to horizon N=287
python3 synthesis/universe_engine.py

# Synthesize the 168 Hz Z_7 Planck Meander acoustic projection (WAV)
python3 audio/planck_meander.py
```
