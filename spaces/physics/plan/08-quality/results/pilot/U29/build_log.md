# U29 Two states — build log, pilot (beats 1–4, procedure steps 1–4)

## Word count

- `unit_part.md`: 6,091 words by `wc -w` (which counts symbols and equation fragments as words); about 4,900–5,200 words of running prose excluding display equations and problem statements. Target for the pilot: ≈ 6,000. Estimated reading time at the plan's 600 words per study hour: ≈ 10 hours of the unit's 18.
- `brief.md` 1,577 words; `solutions.md` separate.
- Beats: 1 ≈ 900, 2 ≈ 1,900, 3 ≈ 2,200, 4 ≈ 1,100 (wc words).

## Departures from the spec, and why

1. **P4 split across beats 4 and 5.** The Arc lists `[P4]` under beat 4 *and* beat 5; the problems YAML says `beat: 5`. The task itself spans both (static-field precession, then rotating field and Rabi). I placed the first half (precession in a static field) in beat 4 as "U29-P4, first part" and left the Rabi half for beat 5. The gate status of a half-problem is unclear.
2. **Polariser angle written α, not θ.** The spec writes Malus as `cos²θ`, but θ is the Bloch polar angle from beat 3 and the polariser angle maps to 2× the Bloch angle. Using one letter for both would make the doubling unreadable. α is used for polariser angles throughout.
3. **P1 set-up changed.** As written ("using a phone screen … Photograph each") the phone would have to be both the light source and the camera. The draft uses another screen (laptop, tablet, second phone) as the source and the phone as camera. It also says how to hold the lenses (one lens of each pair, because a pair's two lenses are fixed parallel in the frame) and adds 22.5° and 67.5° so the reader sees a curve, not three points. The solution adds exposure locking and gamma correction (or matching exposure times), because a JPEG's pixel values are not proportional to intensity. A gamma of 2.2 makes ¼ look like 0.53, which would wreck the comparison.
4. **Spin defined operationally via μ = γS.** The spec says "define spin by its measurements" but must also deliver `S = (ħ/2)σ`. I define S as μ/γ, state that the magnets measure ±ħ/2, and in beat 4 justify "angular momentum" through the torque equation d⟨S⟩/dt = γ⟨S⟩ × B. An expert reader should check that this is not circular. The electron's γ ≈ −1.76 × 10¹¹ s⁻¹T⁻¹ and μ_B are given as measured numbers with no g-factor explanation.
5. **The Rosetta line for F02 is in beat 4.** I put the Eigenmodes dictionary sentence (H ↔ stiffness matrix, stationary states ↔ normal modes) at the point where stationary states are defined, not with ammonia in beat 6. Beat 6 can repeat it as "two coupled pendulums", as the spec's Rosetta line says.
6. **F11 is not named in beats 1–4.** It is forged in this unit, but its Rosetta content (splitting, mixing, oscillation) arrives in beat 6. Only plain words are used before then.
7. **A three-pass mapping was imposed.** The spec gives no passes per beat. I assigned: beat 1 observation and estimate; beat 2 estimate (photon rate, Stern–Gerlach deflection) then model; beat 3 machinery only; beat 4 estimate (classical torque), model (field along z), machinery (d⟨A⟩/dt = (i/ħ)⟨[H, A]⟩). Beat 3 has no estimate pass at all. That seems right for pure formalism, but it breaks the voice guide's "each main idea told three times".
8. **No figures built.** The brief mentions a static Bloch-sphere figure, and artifact X1 belongs to P1. Neither was built, because the pilot scope was steps 1–4 for text, brief, solutions and log. The text does not refer to any figure.

## Things needed that the pack lacked, or left ambiguous

1. **Mathematics that no ancestor teaches.**
   - *Cauchy–Schwarz inequality.* The Must-contain requires `ΔAΔB ≥ ½|⟨[A,B]⟩|` "from Cauchy–Schwarz", but no ancestor's Teaches list contains Cauchy–Schwarz. U07 has only "inner products", and that is for real vectors. I taught it in three lines in beat 3.
   - *Exponential of a matrix.* `e^{−iHt/ħ}` is used, but no ancestor teaches functions of a matrix. I defined it as Σ e^{−iE_n t/ħ}|n⟩⟨n| and noted that it agrees with the Taylor series.
   - *Adjoint, Hermitian and unitary matrices.* These are complex generalisations of U07's real material and are arguably implied by this unit's Teaches ("state vectors in a complex vector space").

   Procedure step 1 says to *stop* when a needed result is untaught. The unit's Teaches list is written at topic level, so it is ambiguous whether supporting mathematics for a Must-contain derivation counts as taught. I proceeded rather than stopping. This is the most consequential ambiguity in the procedure.
2. **Titles of later units.** Convention §9 forbids cross-references by number alone. The pack gives titles for ancestors and for U30 and U38, but not for U32, U34, U36 or U51, which are named in Hand-offs. I could promise only "a later unit" for spin as rotation. Wording such as "*Wave mechanics*" for U30 was taken from pack §5.
3. **The atomic mass unit.** "u" is in no ancestor list. I nearly used it and replaced it with kg. The conventions' atomic-scale shorthand row lists eV, Å, a₀, α, ħc, k_B·300 K, but not u.
4. **Circular-polarisation handedness.** The pack does not say which of (1, ±i)/√2 U19 called right-handed. The draft names |R⟩ = (1, i)/√2 and says the naming is a convention. That needs checking against built U19.
5. **Symbols the conventions do not cover.**
   - γ is the gyromagnetic ratio here but the Lorentz factor in U15.
   - Ω is the Rabi frequency in the spec (beat 5) but multiplicity in conventions §3.
   - μ is the magnetic moment here, but conventions §3 assign it to chemical potential.
   - U is the unitary matrix.
   - "Larmor" is both U22's radiation formula and this unit's precession; the draft adds one clause to separate them.

   The conventions say builders "must not improvise" clash resolutions, yet no resolution is given for these.
6. **The fold format** for hidden solutions in markdown is unspecified. I used "*(Worked solution behind the fold: U29-Pn.)*".
7. **Technique tags** (T14, T43, T58, …) are meaningless without the framework file, so a builder cannot check that the problems exercise them.
8. **Cast assignment of the photon.** The photon is both "the Beam" (its listed costumes include photon) and an instance of "the Spin" (whose costumes include polarisation). The draft says both, which may read as double-casting.

## Faults in the spec (proposed corrections)

1. **Orphan Teaches item.** "Mixed states of a two-state system (unpolarised light and the density matrix, first look)" is in Teaches but in no Arc beat, no Must-contain item and no problem. The builder of beats 5–7 will have to invent its place. *Proposal:* add a sentence to Arc beat 2: an oven's silver atoms and a lamp's light pass any filter with probability ½, which no vector in ℂ² does. That seeds ρ̂, which can be resolved in beat 7 after tensor products. Add `ρ̂ = ½(1 + r·σ)`, |r| ≤ 1, to Must-contain. Alternatively, drop it from Teaches and leave it to U38 (*Mixed states, entanglement and information*), whose title suggests it owns the topic.
2. **P4 placement.** Split P4 into U29-P4a (precession, beat 4) and U29-P4b (rotating frame, Rabi, proton at 1.5 T, beat 5). Alternatively, make the Arc and YAML agree on beat 5 and drop `[P4]` from beat 4, in which case beat 4 has no problem. Decide which half carries the gate.
3. **P1 wording.** Proposed: "Using a laptop or second screen as source, your phone's camera with exposure locked, and one lens from each of two pairs of polarising sunglasses: find the extinction angle, then insert the second lens at 0°, 22.5°, 45°, 67.5°, 90° between source and crossed lens. Compare relative brightness, corrected for camera gamma, with ¼ sin²2α. Effect: 25 % of full; main error: camera response."
4. **Add to U29 Teaches** (or to U07): "Cauchy–Schwarz inequality (complex); functions of a Hermitian matrix via its eigenbasis (matrix exponential)". Then the ledger can mark them as taught, not improvised.
5. **Word budget.** Beats 1–4 already need ~6,000 words. That leaves ~4,800 of the 10,800 for beats 5–7 (rotating frame, Rabi, NMR, P5 code; general 2×2 H, ammonia, avoided crossing, neutrinos, P6/P7/P9; tensor products, singlet/triplet, correlation, P8), plus the seed card, drill and the orphan density matrix. That is likely to force compression in the densest beats. *Proposal:* raise planned hours to ~22 (≈ 13,000 words), or move mixed states to U38.
6. **Conventions additions.** Gyromagnetic ratio γ (and the Lorentz factor written γ only in U15–U22 contexts, or as γ_L), Rabi frequency Ω_R (keeping Ω for multiplicity), magnetic moment μ (with chemical potential μ_c where both occur), circular-polarisation handedness, atomic mass unit "u" in the atomic-scale row.
7. **Pack generator.** Include the titles of every unit named in Hand-offs and Needed-by, so that builders can cross-reference by title as §9 requires.

## Self-checks (step 4) — results

- **Ledger lint.** Went term by term through the draft against the brief's ledger. Fixed:
  - "u" (atomic mass unit) was undefined; replaced.
  - μ was being used for both the magnetic moment and an eigenvalue in the Hermitian proof; the eigenvalue was renamed κ.

  Plain words used without definition, judged to need none: "photon counter", "glass plate", "microwaves" (U19/U22), "quarter-wave plate" (U20). Not in the ledger but used: "Kronecker delta" (U09, known) and "Poincaré sphere" (new, defined in place). Both are now recorded.
- **Contract.** Every Must-contain item that belongs to beats 1–4 is present. These are:
  - polarisation as complex 2-vectors in linear and circular bases; Malus as a probability;
  - the Stern–Gerlach force ∇(μ·B), two spots, and sequential z–x–z (in P2);
  - Dirac notation, completeness and unitary change of basis;
  - Hermitian operators with real eigenvalues and orthogonal eigenvectors (with proof); the Born rule, expectation values and projection;
  - the uncertainty relation from Cauchy–Schwarz;
  - the Pauli matrices, the commutator relation, S = (ħ/2)σ, the eigenstates of n·σ (P3) and the Bloch vector ⟨σ⟩;
  - the Schrödinger equation and ω_L = γB.

  The rotating frame is deferred to beat 5. Present but not in Must-contain: d⟨A⟩/dt = (i/ħ)⟨[H, A]⟩ and the exact torque equation for ⟨S⟩. These are small, serve the "angular momentum" justification, and are harmless for U30.
- **Traps.**
  - "Third polariser adds light" is named before the formalism (beat 1, wave terms) and checked after it (beat 2, projection; beat 3, a walk on the sphere).
  - "Spin is the electron rotating" is answered: spin is defined by measurement.
  - Global versus relative phase is handled in beat 2 and P2.
  - "Entangled particles signal": not in scope.
- **Hand-offs.** U30 receives Dirac notation, Hermitian observables, the Born rule, unitary evolution, iħ d|ψ⟩/dt = H|ψ⟩ and e^{−iHt/ħ}, stated in basis-independent form so that they carry over to infinite dimension. U32 receives the Pauli matrices, with the explicit promise that the rotational meaning comes later.
- **Conventions.**
  - Checked: SI units; e > 0, electron charge −e (stated as "negative charge"); S = (ħ/2)σ; e^{−iHt/ħ}; plane wave e^{i(kz − ωt)}; ⟨x⟩ for averages; k_B·300 K ≈ 1/40 eV.
  - No hats are used on operators: no line places an operator and its own eigenvalue under the same letter.
  - Cross-references are by title, with one recalled fact.
- **Arithmetic.** Every number in the text and solutions was recomputed in python:
  - photon rate 3.3 × 10¹⁵ s⁻¹ for 1 mW at 650 nm; 30 km spacing at 10⁴ s⁻¹;
  - Stern–Gerlach: F = 9.3 × 10⁻²¹ N, a = 5.2 × 10⁴ m/s², v = 548 m/s at 1300 K, t = 64 μs, deflection 0.105 mm;
  - μ_B = 9.27 × 10⁻²⁴ J/T = |γ_e|ħ/2;
  - 28.0 GHz/T; splitting 1.16 × 10⁻⁴ eV ≈ k_BT/220;
  - P1 ratios 0, ⅛, ¼;
  - Pauli products and commutators;
  - P3 eigenvectors and ⟨σ⟩ = n on random angles;
  - the uncertainty inequality on random states;
  - P4a precession with `scipy.linalg.expm`.

  All agree.
- **Volatile facts.** None; the unit is durable. The measured constants are quoted to two significant figures.
- **Solvability.** I re-solved P2, P3 and P4a from the text alone.
  - P2 originally had a hidden ambiguity: the x data leave one relative phase undetermined. The resumption paragraph used to say "up to phases that change nothing", which was false for that relative phase. It now says that choosing δ = 0 is choosing which axis is called x.
  - P3 needs half-angle identities, which are known from U01/U03 trigonometry.
  - P4a needs only the eigenbasis definition of the exponential, given immediately before.
  - P1 is solvable with Malus's law from beat 1.
- **Not done (outside pilot scope).** Step 5 (cold and expert reads), figures, simulations, and beats 5–7.

## Concerns for the readability test to probe

- Beat 3 is ~2,200 words of machinery with only one problem (P3) at its end. A cold reader may flag **L (long)** between the completeness relation and P3. A small check-yourself step could be inserted (e.g. "build S_y from |±y⟩ yourself").
- The step "preserves every norm ⇒ U†U = 1" (beat 4) and the imaginary-part step in the uncertainty proof are the likeliest **J (jump)** findings.
- In beat 2 the conjugate in ⟨e|ψ⟩ is motivated by a circular analyser. That depends on the reader accepting "quarter-wave plate + lens" from U20 as an analyser for circular light.

## Readability test, round 1

Inputs: `cold_read_report.md` (40 findings: U 6, J 17, W 2, P 1, A 13, L 1) and the U29 section of `expert_read_report.md` (6 findings, verdict fail). All six expert findings and all U, J and P findings were accepted; no finding was rejected. W, A and L findings were also all fixed, some only partly (noted). The word count went from 6,091 to 6,393 by `wc -w` after compensating cuts. The cuts were: shorter beat-1 explanations; a shorter photon-rate passage; a shorter Jones-vector recap; the handedness-convention sentence (made redundant by fixing |+y⟩); the walk-on-the-sphere sentence; the paramagnet remark in beat 4; the Hamiltonian-naming paragraph; and several signposting phrases. The cold read has not been rerun on the changed beats (step 5 allows three rounds; round 2 is pending).

| # | Code | Finding (short) | Decision | Change |
|---|---|---|---|---|
| C1 | A | "quarter as bright" reference unclear | Accepted | Reference is now "all lenses lined up with the screen's polarisation" |
| C2 | P | P1 not runnable: brightness from photo, 0° direction, reference | Accepted | P1 text now defines 0° (brightest), the reference arrangement, and the exposure-time-matching method; solution updated |
| C3 | A | "how big the effect is" | Accepted | Replaced with "estimate how far off your measurement could be and why" |
| C4 | A | Photon counter set-up: two lenses plus film; laser polarisation | Accepted | Dimmed laser now passes a first lens standing in for the screen's film, then middle and last lenses |
| C5 | W | Why the Jones vector is complete | Accepted | Clause added: it predicts every device for bright light; it is a guess the section tests |
| C6 | U | "analyser", "overlap" | Accepted | Analyser defined; "overlap" removed |
| C7 | A | **e** real, then complex; "size" | Accepted | "Now let **e** be any normalised pair, possibly complex"; "modulus" used |
| C8 | U | \|α°⟩ not defined | Accepted | \|α⟩ = (cos α, sin α) defined with examples |
| C9 | J | Projection versus quarter-wave plate + lens analyser | Accepted (= E2) | Circular analyser is now plate, lens, plate turned back; projection stated for analysers that pass \|e⟩ unchanged |
| C10 | J | "Any polarisation is a combination" unshown | Accepted | Explicit decomposition into H, V and into R, L given |
| C11 | J | F_z = μ_z ∂B_z/∂z unjustified | Accepted | μ_x, μ_y turn rapidly about the strong field (forward reference to section 4), so their pushes average out |
| C12 | J | 550 m/s unexplained | Accepted | √(3k_BT/m) from *Ensembles* shown |
| C13 | J | Random directions ⇒ uniform cos θ | Accepted | "Equal probability for equal solid angle; equal solid angles are equal steps in cos θ" |
| C14 | A | Beam direction; y magnet impossible along beam | Accepted | Beam along y stated; for the y magnet the beam is sent along x |
| C15 | J | Atom's state as ℂ² by analogy only | Accepted | Framed as a guess tested by P2 and the y argument |
| C16 | U | Spin, Beam, Principle, Eigenmodes undefined | Accepted, partly | The Spin and the Beam are now glossed in one sentence; Superposition is already glossed in place; the Eigenmodes sentence states its dictionary. The real fault is the pack: §2 does not tell the cold reader that this vocabulary was met earlier (see proposal below) |
| C17 | A | "Spin" two meanings | Accepted | Lower-case spin is "an observable of the Spin, the system" |
| C18 | A | P2 phase undetermined, orthogonality | Accepted | P2 statement gives "+x never goes to −x" and asks the reader to fix and state the phase |
| C19 | J | Recombination mechanism, no added phase | Accepted | "A second, reversed magnet … adding no phase to either"; solution updated |
| C20 | J | δ = 0 ⇔ choice of x asserted early | Accepted (= E1) | Rewritten: a different δ is physically different and only renames the transverse axis (δ = 90° is y); global phase is a phase on the whole state; forward reference to section 3 |
| C21 | A | Which of (1, ±i)/√2 is +y; handedness | Accepted | \|+y⟩ = (1, i)/√2 fixed; section 4 shows that the opposite choice reverses the precession (left-handed axes) |
| C22 | U | ℂ² | Accepted | "The set of all such pairs is written ℂ²" |
| C23 | J | (MN)† = N†M† | Accepted | "As writing out the entries of a 2 × 2 product shows" |
| C24 | U | "beat" | Accepted | All occurrences replaced by "section" |
| C25 | L | Section 3 long without a task | Accepted, partly | Added a check-yourself step (\|+x⟩⟨+x\| + \|−x⟩⟨−x\| = 1); no new problem added (none may be added without a spec change) |
| C26 | J | Hermitian proof misses eigenbasis/degenerate case | Accepted (= E3) | ℂ² argument added: one eigenvector exists, and its orthogonal partner is forced to be an eigenvector; "can serve as an apparatus" → "is a possible observable" |
| C27 | W | Why ħ/2 | Accepted | Forward promise moved to the definition; section 4 now states that the precession rate and moment give ħ/2 |
| C28 | J | γ of electron, e/m vs e/2m | Accepted | γ stated as measured, ≈ −e/m_e, twice the classical loop value, with the factor of two attributed to relativistic quantum theory (a later unit) |
| C29 | A | "each outcome has its own state"; no-state claim | Accepted | "When A's two eigenvalues are different"; the claim is now argued from \|±z⟩ splitting along x |
| C30 | A | Symbol overload α, β, γ, z | Accepted, partly | Vectors renamed f, g, h; complex number renamed w. A, B (observables) against **B** (field) kept: different sections, and bold marks the field |
| C31 | J | Cauchy–Schwarz expansion skipped | Accepted | Expansion written out, with the bra of c\|f⟩ = c*⟨f\| |
| C32 | J | n·S as observable assumed | Accepted | Motivated by component-along-n and flagged as a guess that P3 tests (eigenvalues ±ħ/2) |
| C33 | J | \|−n⟩ antipodal asserted | Accepted | (−n)·σ = −n·σ argument added |
| C34 | A | Sphere x, y vs lab x, y | Accepted | "Its axes are labels for states, not directions in the laboratory" |
| C35 | U | "great circle" | Accepted | Replaced with "the circle through both poles and the sphere's x axis" |
| C36 | J | U(t+dt) = U(dt)U(t) unstated | Accepted | Stated, with the condition that the field does not change |
| C37 | J | Rule for building H from classical energy | Accepted | Rule stated: replace each classical quantity by its observable |
| C38 | A | ω_L sign for γ < 0 | Accepted (= E4) | Splitting ħ\|γ\|B; ω_L = \|E₋ − E₊\|/ħ; for γ < 0 the turning is reversed; \|γ\|/2π = 28 GHz/T |
| C39 | J | d⟨A⟩/dt and index step skipped; [S_j, S_i] never stated | Accepted | Product-rule line written out; commutator derived from the Pauli relation; index step written out with ε_jik = ε_ikj |
| C40 | A | "gate" undefined; answers follow problems without warning | Accepted | Gate defined at its first use (P2); each problem ends "Stop here until you have your own answer …; the next paragraph uses the result" |
| E1 | expert | δ called global | Accepted | See C20 |
| E2 | expert | Projection for a QWP + lens analyser | Accepted | See C9 |
| E3 | expert | Spectral theorem / degenerate case | Accepted | See C26 |
| E4 | expert | Sign of γ in splitting, ω_L, 28 GHz/T | Accepted | See C38 (text and solutions) |
| E5 | expert | "Never turn up into down" too strong; "much weaker" | Accepted | "Up along the field … down along it"; "a second field, usually much weaker" |
| E6 | expert | t_M "absorbed" should be "transmitted" | Accepted | Solutions P1 corrected; P1 error discussion updated for the exposure-matching method |

Tally: cold read U 6/6, J 17/17, P 1/1, W 2/2, A 13/13, L 1/1 accepted (C16, C25 and C30 only partly carried out); expert 6/6 accepted. Rejected: none.

**Lessons for the spec and procedure from round 1:**
1. Pack §2 gives the cold reader only units' "teaches" lists. Plan vocabulary such as Cast names, Principles and Forms (introduced by earlier units under conventions §4) therefore always reads as undefined. *Proposal:* `make_brief.py` should append to §2 the Cast members, Principles and Forms already named by ancestor units, and the readability test should pass that list to the cold reader.
2. Physical errors E1 and E2 were both introduced during my own step-4 self-check edits or survived them. A self-check by the drafting instance is weak on physics, so the procedure's separate expert read earns its place.
3. The cold reader cannot tell where problem solutions end and narrative resumes. The conventions should fix one marker for "stop here" and one for the fold.
