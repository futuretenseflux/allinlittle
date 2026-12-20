# Cold read report: U29 "Two states"

Reader: knows U01–U12, U15–U20, U22–U28 as listed, plus school arithmetic. Read once, in order.
Findings are in text order, each tagged with the paragraph's opening words and a code.

Tally: U 6, J 17, W 2, P 1, A 13, L 1. Total 40.

## Findings

1. **A** "Now take a second pair of sunglasses." The text says the lit screen is "about a quarter as bright as with no lenses crossed at all". It is unclear whether the reference is the bare screen or the all-aligned arrangement that Problem P1 uses later. Tinting makes these differ.
2. **P** "Problem U29-P1 · Three polarisers". The text gives no way to turn a photo into a brightness. Pixel values, camera gamma and auto-tone are not mentioned. It does not say how to find the 0° direction of the screen's polarisation. It also does not say that the last lens must be rotated from extinction to give the "all three aligned" reference. I cannot run it as written.
3. **A** Same problem: "Say how big the effect is". "The effect" has no referent, and there is no guidance on estimating the error.
4. **A** "*The quantum scale* showed you that light of frequency *f*…". The text says "Put a photon counter behind the three lenses", but the setup has two lenses plus the screen's own film. A laser pointer is not stated to be polarised, so the starting state |0°⟩ has no source.
5. **W** "That is a strong claim, and it needs a description…". The text says to "take" the classical Jones vector as the complete state of a single photon. The only reason given is that a description was needed and the Jones vector already exists. Nothing says why it should be complete.
6. **U** "A lens with its axis along the real unit vector…". "Analyser" and "overlap" are used without being defined.
7. **A** Same paragraph. **e** was a real unit vector and then becomes "the state the analyser passes", which can be complex. "Size" stands in for modulus.
8. **U** "And what is the photon's state after it has passed?". |0°⟩, |45°⟩ and |90°⟩ are used as states, and the text never says |α°⟩ = (cos α, sin α).
9. **J** Same paragraph. The rule is "a photon that has passed an analyser for |e⟩ is in the state |e⟩". The text's own circular analyser is a quarter-wave plate followed by a lens, and that leaves the photon linearly polarised, not circular. The justification given ("light behind a lens is polarised along the lens's axis") covers only a single lens.
10. **J** "Two states deserve names." "Any polarisation can be written as a combination of either pair" is asserted and not shown. Sums of kets with coefficients have not been introduced.
11. **J** "Polarisation belongs to light." F_z = μ_z ∂B_z/∂z is reached by dropping the other force components, with "to good approximation" as the only justification. Why μ_x ∂B_x/∂x and the rest vanish is not said.
12. **J** "It is worth seeing how big this is…". The 550 m/s speed at 1300 K is given with no derivation. It checks as √(3kT/m), but the text does not say so.
13. **J** "What pattern should they make?". The step from "random directions" to "cos θ evenly spread" is compressed. It needs "equal probability per unit solid angle", and that is not stated.
14. **A** "The plate shows two spots…". The beam direction is never given. "x across the beam" and, later, a magnet along y are unclear: a y-magnet is impossible if the beam runs along y.
15. **J** "These are the photon's rules with new labels." The atom's state is declared to be a pair of complex numbers obeying the Born rule, on the strength of the analogy alone. The reason for "complex" comes only later.
16. **U** Same paragraph. "The Spin of this book" and "the Beam, met before as a ray and as a wave" are named structures that are not in "What you know". The same goes for "Principle (of Superposition)" and "Eigenmodes again" later.
17. **A** Same paragraph. Photon polarisation is "the Spin", but "spin" later means the angular-momentum observable S. The word has two meanings.
18. **A** "Problem U29-P2 · Silver atoms in series". "Express |±x⟩ as columns" has no unique answer. The relative phase is free, and the problem does not say so or say to fix a convention. Orthogonality of |+x⟩ and |−x⟩ must be inferred.
19. **J** Same problem. "Recombined" has no mechanism, and the answer silently assumes the two routes pick up no relative phase.
20. **J** "The states are |±*x*⟩ = …". "Choosing δ = 0 is choosing which direction across the beam we call x" is asserted before anything links phase to spatial direction. That link arrives only with φ on the Bloch sphere. It also sits oddly beside "relative phase is physics".
21. **A** "There is a third direction, *y*…". Which of (1, ±i)/√2 is |+y⟩, and the right-handedness of x, y, z, are never fixed. The sign of σ_y, and so the commutator [σ_x, σ_y] = 2iσ_z, depends on this ("The observable for the z magnet…" says "build S_y in the same way").
22. **U** Same paragraph. ℂ² is not defined.
23. **J** "A state is a column of complex numbers…". "Like the transpose, the adjoint of a product reverses the order" assumes the transpose rule is known. U07 lists matrix multiplication but not this.
24. **U** Same paragraph. "The inner product ⟨φ|ψ⟩ of the last beat": "beat" is undefined. It is used again as "next beat" and "this beat".
25. **L** Section 3, from "A state is a column…" through "The converse makes the rule general". That is about 1.5 pages of definitions and proofs. Nothing to do or see, except a pointer back to P2.
26. **J** "The converse makes the rule general". The proof shows only that eigenvectors of different eigenvalues are orthogonal. It does not show that a full eigenbasis exists or handle repeated eigenvalues. "Every Hermitian matrix can serve as an apparatus" is also a leap from mathematics to what can be built.
27. **W** "Apply this to the silver atom." Spin is "defined" as having values ±ħ/2. Why ħ/2, and not ħ or 1, is not given until the last paragraph.
28. **J** Same paragraph. "The moment is set by one electron" and γ ≈ −1.76 × 10¹¹ are asserted. Why this γ is e/m rather than e/2m is unexplained.
29. **A** "A commutator that is not zero has a physical meaning." "When each outcome has its own state" is ambiguous. It presumably means non-degenerate. "No state gave a certain answer to both" is backed by an experiment that tested only |±z⟩ and |±x⟩.
30. **A** "How incompatible can be measured." and "Define two new vectors". Symbols are overloaded: |α⟩, |β⟩, |γ⟩ against the angle α and the gyromagnetic ratio γ; *z* as a complex number against *z* as a direction; A, B as observables against **B** as the field; ⟨…⟩ as inner product, mean and vector of means.
31. **J** "Define two new vectors". "Multiplying it out gives…" skips the algebra. It uses the bra of c|α⟩ being c*⟨α|, which is not stated.
32. **J** "One question remains for a single spin." That the observable for a magnet along **n** is **n**·**S** = (ħ/2) **n**·**σ** is assumed by treating **S** as a vector. No experiment or argument is given.
33. **J** "The eigenvalues are ±1…". "|−**n**⟩ is the point diametrically opposite" is asserted. It needs (−**n**)·**σ** = −**n**·**σ**, which is not stated.
34. **A** "Polarisation lives on the same sphere…". The sphere's "x axis" and "±y" are abstract axes, but x and y have meant lab polarisation axes. They look like the same axes.
35. **U** Same paragraph. "Great circle" is not defined.
36. **J** "Over a short time d*t*…". Going from U(dt) to |ψ(t+dt)⟩ − |ψ(t)⟩ = −(i/ħ)H dt |ψ(t)⟩ needs U(t+dt) = U(dt)U(t) with the same H at every time. That is not stated.
37. **J** "Now the quantum model." "The energy −**μ**·**B** becomes the Hamiltonian" replaces **μ** by γ**S** as an operator. That rule is never stated.
38. **A** "The polar angle θ stays fixed…". The text says ω_L = (E₋ − E₊)/ħ. For γ < 0, E₋ − E₊ = γħB is negative, while ω_L was defined as |γ|B > 0. The sign is inconsistent.
39. **J** "The agreement with the classical picture is not an accident…". The text says "give" for d⟨A⟩/dt = (i/ħ)⟨[H, A]⟩ and "turn this into" for the index step. Both skip real algebra. The formula [S_j, S_i] = iħ ε_jik S_k is quoted but never stated earlier.
40. **A** "(gate)" and "(Worked solution behind the fold…)". "Gate" is undefined. The paragraph after each problem reads as ordinary text but contains the answers. I could not tell whether I was meant to have stopped before reading them.

## Problems attempted

**P1 (experiment).** I cannot run it. Prediction relative to all-aligned = 1: cos²α · cos²(90° − α) = sin²(2α)/4. That gives 0 at 0°, 0.125 at 22.5°, 0.25 at 45°, 0.125 at 67.5° and 0 at 90°. The peak is a quarter of the reference, about two stops down. The main error is probably setting the angle by hand: the slope is ½ per radian at 22.5°, so ±5° gives ±35% there and almost nothing at 45°. Camera tone-mapping and non-linearity come next. The text gives no help with either, which is finding 2.

**P2.** From the z splits, |a|² = |b|² = ½. Dropping a global phase and choosing δ = 0 gives |+x⟩ = (1, 1)/√2. Orthogonality (a −x atom never passes a +x filter) gives |−x⟩ = (1, −1)/√2.
- With the detector: P(+x) = P(−x) = ½. Each x beam then gives ½ and ½ along z, so P(+z) = P(−z) = ½.
- Without the detector, the amplitude for −z is (1/√2)(1/√2) + (−1/√2)(1/√2) = 0. The amplitude for +z is ½ + ½ = 1. So P(+z) = 1 and P(−z) = 0.

**P3.** Write c = cos θ and s = sin θ. det(M − λ) = λ² − c² − s² = λ² − 1, so λ = ±1.
- For +1: v = [(1 − c)/s] e^{iφ} u = tan(θ/2) e^{iφ} u. Normalised, this is (cos(θ/2), e^{iφ} sin(θ/2)).
- For −1: (−sin(θ/2), e^{iφ} cos(θ/2)).
- Any (a, b) can be given a ≥ 0 real by a global phase. Then a = cos(θ/2) and b = e^{iφ} sin(θ/2) for some θ ∈ [0, π] and φ.
- Expectation values: ⟨σ_z⟩ = cos²(θ/2) − sin²(θ/2) = cos θ. ⟨σ_x⟩ = 2 Re(a*b) = sin θ cos φ. ⟨σ_y⟩ = 2a Im b = sin θ sin φ. So ⟨**σ**⟩ = **n**.
- Uncertainty: ΔS_x² = (ħ²/4)(1 − n_x²), and likewise for y. The product is (ħ²/4)√((1 − n_x²)(1 − n_y²)). The right side is (ħ/2)|⟨S_z⟩| = (ħ²/4)|n_z|.
- (1 − n_x²)(1 − n_y²) = n_z² + n_x²n_y² ≥ n_z², so the inequality holds. Equality holds when n_x n_y = 0.

**P4, first part.** e^{−iHt/ħ} = diag(e^{iγBt/2}, e^{−iγBt/2}). So |ψ(t)⟩ = e^{iγBt/2}(cos(θ/2), e^{i(φ−γBt)} sin(θ/2)). The global phase drops out, so θ is fixed and the azimuth is φ − γBt.
- The Bloch vector is (sin θ cos(φ − γBt), sin θ sin(φ − γBt), cos θ).
- Classically, dS/dt = γ **S**×**B** with **B** along z gives S_x′ = γB S_y and S_y′ = −γB S_x. That is azimuth rate −γB, the same motion, at |γ|B.

## Three questions

- **What question was this text answering?** How do you describe a two-outcome system (photon polarisation, silver-atom spin) so that measurement probabilities, the surprising three-polariser result and motion in time all follow?
- **Card (three things):**
  1. A state is a normalised pair of complex numbers. The probability is |⟨e|ψ⟩|², and the state becomes |e⟩ after passing. Amplitudes add, relative phase matters, and global phase does not.
  2. An observable is a Hermitian matrix: its eigenvalues are the outcomes, and spin is S = (ħ/2)σ. Non-commuting observables obey ΔA ΔB ≥ ½|⟨[A, B]⟩|.
  3. iħ d|ψ⟩/dt = H|ψ⟩, so |ψ(t)⟩ = e^{−iHt/ħ}|ψ(0)⟩. Stationary states only pick up phase. A spin in a static field precesses at ω_L = |γ|B.
- **What did the text promise would come later?**
  - The second part of P4 in "the next beat": a weak second field that keeps pace with the precession turns up into down.
  - *Wave mechanics* will give position and momentum operators with [x, p] = iħ.
  - The text says "the next beat will show why [spin] deserves to be called an angular momentum". It delivers this itself in its last paragraphs, so the promise is kept at once.
