# Cold read, round 2: U29 "Two states"

Reader: knows only the listed units (U01–U12, U15–U20, U22–U28) plus school arithmetic.

Two limits of this read:
- The worked solutions ("behind the fold") were not in the input, so I could not check any problem against them.
- This unit's own "Teaches" list was not in the input. I treated only the "What you know" list as known.

## Findings by code

Totals: U 5, J 7, W 3, P 0, A 9, L 3 (27 in all).

### U (undefined)

1. **"So a quantity you can measure, an *observable*, is a Hermitian operator"**: "operator" is never defined. The reader guesses it means matrix, because the text has only used matrices.
2. **"This is Eigenmodes again"**: the capitalised "Eigenmodes" is not defined. The reader guesses it means normal modes.
3. **"Those matrices are the *Pauli matrices*"**: **S** = (ħ/2)**σ** treats **σ** as a triple of matrices without saying so. The text only states σ = (σ_x, σ_y, σ_z) indirectly, later, in P3 and in **n**·**σ**.
4. **"The polar angle θ stays fixed"**: ω_L = |E₋ − E₊|/ħ uses E₊ and E₋ without defining them. The reader infers they are the energies of |±z⟩.
5. **"…When *Wave mechanics* gives position and momentum operators with [x, p] = iħ"**: this is a unit the reader has not met, and "position and momentum operators" and [x, p] are unexplained. As an aside it is harmless, but it reads as if it were known.

### J (jump)

1. **"Call any device that passes light of one polarisation intact…"** (the quarter-wave plate, lens, quarter-wave plate sandwich): the text asserts that this makes an analyser for circular light and lets it out still circular. The reader knows wave plates from *Light in matter* but is not told what a quarter-wave plate does to circular light. The conjugation fix that follows rests on this claim, so it matters. Missing: one sentence saying the first plate turns circular into linear along the lens axis, the lens passes it, and the second plate restores the circle.
2. **"In a *Stern–Gerlach apparatus* the atoms fly along *y*…"**: **F** = ∇(**μ**·**B**) has terms other than μ_z ∂B_z/∂z. The text drops them because μ_x and μ_y "turn rapidly about the strong field (section 4 shows why)". Section 4 never returns to this. The reader would have to connect Larmor precession to the averaging, and is never told that the precession is fast compared with the 64 µs crossing time.
3. **"For the silver atom the moment is that of one electron…"**: silver has 47 electrons, and no reason is given for "one electron". The comparison with a charge in a loop also needs the loop ratio q/2m, which is not stated. The reader could derive it from μ = IA and L = mvr but is not told to.
4. **"Each component turns in the complex plane at angular frequency *E_n*/ħ"**: the step from "H has units of ħ × rate" to "H is the energy observable" leans only on the analogy with E = ħω. It is plausible, but it is the same kind of guess as the earlier ones and is not flagged as a guess.
5. **"This is Eigenmodes again: the Hamiltonian plays the part of the stiffness matrix…"**: stiffness-matrix eigenvalues give ω², while H's eigenvalues give ħω. So "E_n/ħ plays the normal-mode frequencies" is true, but "H plays the stiffness matrix" is loose.
6. **"…It also settles two loose ends."**: the text promised (section 2) to show why the spin's size is ħ/2 "and not some other multiple of ħ". What it delivers is "its size is fixed by experiment, since measuring the precession rate gives γ". That is not a why, and γ was already given as a measured number.
7. **"Had we chosen |+*y*⟩ = (1, −i)/√2, σ_y would change sign, and so would the cross product…"**: the sentence is too compressed. The reader sees that flipping σ_y flips [S_x, S_y], but not how that becomes "the spin would precess backwards" or the earlier "left-handed set of axes, as section 4 confirms". The cross product's definition does not change. What changes is the sign in dS/dt = γS×B.

### W (why)

1. **"We write it |*ψ*⟩, and for now it is just a column…"**: the ket notation is introduced with no reason. Section 3 later says the notation is "built to make them hard to misuse", which helps a little.
2. **"This book calls any system whose every measurement has two outcomes the Spin…"**: the capitalised names "the Spin" and "the Beam" are introduced with no reason. The reader does not need them to follow anything.
3. **"Now the quantum model. Take B along z. The rule for building a Hamiltonian is to take the classical energy and replace each quantity…"**: this is called "the rule" and not a guess, unlike the earlier guesses in section 2. No reason is given. Only later does the agreement with classical precession justify it.

### P (problem)

None. Every problem could be done with the text as given (P1 needs hardware I do not have).

### A (ambiguous)

1. **"Now take a second pair of sunglasses."**: "first lens" changes meaning. In section 1 the "first lens" is the one held at extinction, which the light reaches last and which is later called "the last lens". In section 2 "a first lens, which plays the part of the screen's film" is the first in the light path.
2. **"Call any device that passes light of one polarisation intact and blocks the opposite polarisation…"**: "opposite" is undefined. It means orthogonal for linear light and the other handedness for circular light. The reader only works this out later.
3. **"is the *amplitude* for a photon in state |*ψ*⟩ to pass"**: "amplitude" earlier meant the field amplitude (*E*, "sizes" in the Jones vector). Now it means probability amplitude. A reader who has *The quantum scale* copes, but the word has changed meaning.
4. **"The states are |±*x*⟩ = (|+*z*⟩ ± |−*z*⟩)/√2."**: "A different δ is a physically different state; it would only rename which direction across the beam is called x" reads as a contradiction. The reader cannot tell whether δ is physics or convention.
5. **Symbol reuse.** φ is a state label in |φ⟩, ⟨φ|ψ⟩ (section 3) and the azimuth φ afterwards. χ is a global phase e^{iχ} in section 2 and a bra label in |φ⟩⟨χ|. The letter *a* is a Jones component, an outcome *a_n* and an eigenvalue.
6. **"…and each of the last three terms equals |⟨*f*|*g*⟩|²/⟨*f*|*f*⟩."**: the terms are −X, −X and +X, so "equals" is true only up to sign. The next line's result is right, but the sentence is wrong as written.
7. **"…for negative *γ*, as for the electron, the turning is the other way."**: "the other way" than what? It is only clear after working through P4's sign.
8. **"Take *H* = −*γB_jS_j*… Then d⟨*S_i*⟩/d*t* = (i/ħ)…"**: the imaginary unit i and the index *i* appear in the same line. They are told apart only by roman versus italic type.
9. **"…and *μ_z* = *μ* cos *θ*"**: bold **μ** was the moment vector. Plain *μ* here is its magnitude, never stated.

### L (long)

1. From **"The rule also says what in a state cannot be seen."** to **"Before reading on, find the states…"** (P2): about 8 paragraphs (relative phase, Stern–Gerlach force, numbers, classical smear, two spots, filtering, the guess). Only "as you can check by adding up the entries" invites action, and it comes before this stretch. About 1.2 pages with nothing to check.
2. From **"The same relation changes basis."** to **"Check one: …"** (Pauli): the change of basis, unitarity, observables, the Hermitian proof, the summary and the gyromagnetic ratio and spin paragraph. About a page and a half with no prompt. The Hermitian proof is dense.
3. From **"Start from Superposition."** to P4: linearity, unitarity, Schrödinger equation, eigenexpansion, matrix exponential, classical torque and Larmor frequency. About 1.3 pages with nothing to do before "solve this model".

## Problems attempted

I could not do P1's experiment, so I give only the prediction and an error estimate.

**P1 (predictions only).** With inserted lens at angle α and final lens at 90°: ratio = cos²α · cos²(90° − α) = ¼ sin²2α.

| α | ratio | exposure vs reference |
|---|---|---|
| 0° | 0 | dark |
| 22.5° | 1/8 | about 8× |
| 45° | 1/4 | about 4× |
| 67.5° | 1/8 | about 8× |
| 90° | 0 | dark |

Error: with angle set to ±3° (0.05 rad), δR/R = 4 cot 2α · δα gives about 20% at 22.5° and 67.5°, and almost none at 45° to first order. Add exposure-matching by eye and imperfect polarisers (leakage at "dark"). Both lenses at 0° in the reference cancel each lens's own absorption.

**P2.**
- Take |+x⟩ = (a, b) with |a|² = |b|² = ½ (z outcomes half and half). A global phase makes a real and positive. The relative phase e^{iδ} is free, and I choose δ = 0, so |+x⟩ = (1, 1)/√2.
- |−x⟩ must have zero amplitude with |+x⟩, so |−x⟩ = (1, −1)/√2, up to a global phase.
- Detector present: P(+x) = P(−x) = ½. The final z outcome is ½ and ½ after either beam, so each z outcome has probability ½.
- Detector removed, the beams recombined: amplitude to −z = ⟨−z|+x⟩⟨+x|+z⟩ + ⟨−z|−x⟩⟨−x|+z⟩ = ½ − ½ = 0. Amplitude to +z = ½ + ½ = 1. So P(+z) = 1 and P(−z) = 0.

**P3.**
- n·σ has trace 0 and determinant −cos²θ − sin²θ = −1, so λ² = 1 and λ = ±1.
- For +1: (cosθ − 1)a + sinθ e^{−iφ} b = 0 gives b/a = e^{iφ} tan(θ/2). So |+n⟩ = (cos θ/2, e^{iφ} sin θ/2).
- For −1: |−n⟩ = (−sin θ/2, e^{iφ} cos θ/2).
- Any normalised (a, b): remove a global phase so a is real and non-negative, a = cos(θ/2), |b| = sin(θ/2), b = |b|e^{iφ}.
- Then ⟨σ_z⟩ = |a|² − |b|² = cosθ, ⟨σ_x⟩ = 2 Re(a*b) = sinθ cosφ, ⟨σ_y⟩ = 2 Im(a*b) = sinθ sinφ. So ⟨σ⟩ = **n**.
- Uncertainty check: ΔS_x² = (ħ/2)²(1 − n_x²) and ΔS_y² = (ħ/2)²(1 − n_y²), since S² = ħ²/4. So ΔS_xΔS_y = (ħ²/4)√((1 − n_x²)(1 − n_y²)). The right side is (ħ/2)(ħ/2)|n_z| = (ħ²/4)|n_z|.
- Need (1 − n_x²)(1 − n_y²) ≥ n_z² = 1 − n_x² − n_y². The left side is 1 − n_x² − n_y² + n_x²n_y², so it holds. ✓

**P4, first part.**
- H = −(γBħ/2)σ_z is diagonal, so e^{−iHt/ħ} = diag(e^{iγBt/2}, e^{−iγBt/2}).
- |ψ(t)⟩ = e^{iγBt/2}(cos θ/2, e^{i(φ − γBt)} sin θ/2).
- The global phase drops out, so the azimuth is φ(t) = φ − γBt and θ is fixed.
- ⟨σ⟩ = (sinθ cos(φ − γBt), sinθ sin(φ − γBt), cosθ).
- Classically, dS/dt = γS×B with **B** = Bẑ gives dS_x/dt = γB S_y and dS_y/dt = −γB S_x. So the azimuth changes at rate −γB and the polar angle is fixed. ✓ The two agree.

## Three questions

**What question was the text answering?** Why does a middle polariser let light through, and what does that say about how to describe a single photon or atom with two outcomes? The answer is a vector of two complex numbers, a probability rule, observables as Hermitian matrices, and time evolution as a unitary change of basis.

**Three things for a card.**
1. A state is a normalised pair of complex numbers; P = |⟨e|ψ⟩|²; measurement projects the state; global phase is invisible and relative phase is physics; a state is a point on the Bloch sphere, with P = cos²(Θ/2).
2. An observable is a Hermitian matrix: eigenvalues are the outcomes, spin is (ħ/2)σ with the Pauli matrices; non-commuting observables are incompatible, with ΔAΔB ≥ ½|⟨[A,B]⟩|.
3. iħ d|ψ⟩/dt = H|ψ⟩, so |ψ(t)⟩ = e^{−iHt/ħ}|ψ(0)⟩; stationary states are eigenvectors of H; a spin in a field precesses at |γ|B, and ⟨S⟩ obeys the classical torque law.

**What was promised for later?**
- *Wave mechanics*: [x, p] = iħ and the position-momentum uncertainty relation.
- A second, weak field keeping pace with the precession, to flip a spin.
- P4's second part "in the next section".
- The factor of two in γ, explained by "relativistic quantum theory".
- Earlier in the text: "section 4 shows why" the sideways components average out (only implicit); why the size is ħ/2 (only partly kept; see J6); "left-handed axes… section 4 confirms" (compressed; see J7); "phase becomes direction in section 3" (kept implicitly, through e^{iφ} in |+n⟩).
