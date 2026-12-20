# U29 Two states — solutions, beats 1–4 (pilot)

All arithmetic and algebra below was checked with numpy/scipy (random states, `scipy.linalg.expm` for the evolution); the check script's output is quoted where it matters.

## U29-P1 · Three polarisers (experiment)

**Set-up.** The 0° direction is the lens orientation giving the brightest view of the bare screen; extinction is at 90°. Source: a screen emitting linearly polarised light (most LCDs; most OLED phones, whose anti-glare circular polariser ends in a linear one). Lens L (last) is a lens of pair 1 held at extinction; lens M (middle) is a lens of pair 2, placed between the screen and L and rotated by an angle β from the screen's polarisation. The camera is your phone; the source must therefore be a different screen (laptop, tablet, second phone).

**Prediction.** Light leaving the screen has intensity I₀. The middle lens passes I₀ t_M cos²β, where t_M (≈ 0.3–0.8 for tinted lenses) is the fraction of light polarised along its axis that the tinted lens transmits. That light is polarised at β; the last lens is at 90°, an angle 90° − β from it, so it passes a fraction cos²(90° − β) = sin²β. Hence

I(β) = I₀ t_M t_L cos²β sin²β = I₀ t_M t_L · ¼ sin²2β.

The reference arrangement (all axes along the screen's polarisation) gives I_ref = I₀ t_M t_L, so the tints cancel in the ratio:

| β | 0° | 22.5° | 45° | 67.5° | 90° |
|---|---|---|---|---|---|
| I/I_ref | 0 | 0.125 | 0.25 | 0.125 | 0 |

(python: 0, 0.125, 0.25, 0.125, 3.7×10⁻³³.)

**Size of effect.** Large: a quarter of full brightness against darkness. The "dark" readings are not zero; cheap polarising lenses have extinction ratios of order 100:1 to 1000:1, so expect 0.1–1 % leakage at 0° and 90°.

**Measuring brightness linearly.** A phone photograph's pixel values are not proportional to intensity: with a typical display gamma of 2.2, an intensity of ¼ shows as a pixel value of about 0.53 of the reference and ⅛ as 0.39 (python: 0.533, 0.389). Two remedies: (a) in the camera's manual ("pro") mode, fix ISO and adjust the exposure time until the 45° picture's centre has the same pixel value as the reference picture; the ratio of exposure times is then the ratio of intensities, predicted 4 (and 8 at 22.5°); (b) undo the gamma by raising pixel values to the power 2.2. Auto-exposure must be off, or every picture is adjusted to look equally bright.

**Main source of error.** With the exposure-matching method of the problem statement, the largest errors are the coarse steps of the camera's exposure times (often factors of about 1.25–1.4 between settings, so ±15–20 % on a ratio) and the angles set by hand. If raw pixel values were compared instead, the camera's response would dominate and could make 0.25 look like 0.5. Angle error: at 45° the curve is flat, so a 5° error hardly matters; at 22.5° the slope is ½ per radian, so ±5° gives ±0.044 on 0.125, about ±35 %. Leakage at extinction adds a small floor.

## U29-P2 · Silver atoms in series (gate)

**States.** Write |+x⟩ = a|+z⟩ + b|−z⟩. The measured frequencies say that atoms in |+z⟩ go to +x half the time: |⟨+x|+z⟩|² = |a|² = ½; and atoms in |−z⟩ do too: |b|² = ½. A global phase can make a real and positive, a = 1/√2, so b = e^{iδ}/√2. The *y* direction is the only thing that could fix δ; for the x states alone any δ will do, and choosing the axes so that δ = 0 defines what we mean by *x* (δ = π/2 would define *y*). So |+x⟩ = (|+z⟩ + |−z⟩)/√2. Then |−x⟩ must be orthogonal to it (atoms in +x never go to −x) and also normalised: |−x⟩ = (|+z⟩ − |−z⟩)/√2, up to a global phase. Check: ⟨−x|+x⟩ = (1 − 1)/2 = 0, and |⟨±z|−x⟩|² = ½ as measured.

**With the detector.** The atom starts in |+z⟩. Amplitudes to reach +x and −x: ⟨±x|+z⟩ = 1/√2, probabilities ½ and ½. The detector records the route, so the routes are distinguishable alternatives and probabilities add (rule of *The quantum scale*). After the x magnet the state is |+x⟩ or |−x⟩ (projection). From |+x⟩: P(+z) = |⟨+z|+x⟩|² = ½, P(−z) = |⟨−z|+x⟩|² = ½. From |−x⟩: likewise ½, ½. So

P(−z) = ½·½ + ½·½ = ½,  P(+z) = ½.

The *z* answer the atom had at the start is erased.

**Without the detector.** The reversed magnet brings the beams together without adding a phase to either (the problem states this). The routes are now indistinguishable, so the amplitudes add, each route's amplitude being the product of the amplitudes along it:

A(+z → −z) = ⟨−z|+x⟩⟨+x|+z⟩ + ⟨−z|−x⟩⟨−x|+z⟩ = (1/√2)(1/√2) + (−1/√2)(1/√2) = 0,
A(+z → +z) = (1/√2)(1/√2) + (1/√2)(1/√2) = 1.

Every atom leaves in |+z⟩: P(+z) = 1, P(−z) = 0. (python: amplitude 0.0.)

**Phases.** The cancellation is due to the relative minus sign inside |−x⟩. Replacing |−x⟩ by −|−x⟩ (a global phase) changes nothing, because |−x⟩ enters the second route twice, once as a ket and once as a bra, and the two signs cancel. This is the trap "global phase physical, relative phase not" resolved.

## U29-P3 · Every state points somewhere (gate)

**Eigenvalues.** n·σ = [[cos θ, sin θ e^{−iφ}], [sin θ e^{iφ}, −cos θ]] has trace 0 and determinant −cos²θ − sin²θ = −1, so its eigenvalues λ satisfy λ² − 1 = 0: λ = ±1. (Faster: (n·σ)² = 1 because σ_i² = 1 and the Pauli matrices anticommute, so λ² = 1.)

**Eigenvectors.** For λ = +1 try v = (cos(θ/2), e^{iφ} sin(θ/2)). First row of (n·σ)v: cos θ cos(θ/2) + sin θ sin(θ/2) = cos(θ/2)[cos θ + 2 sin²(θ/2)] = cos(θ/2)[cos θ + 1 − cos θ] = cos(θ/2). Second row: sin θ e^{iφ} cos(θ/2) − cos θ e^{iφ} sin(θ/2) = e^{iφ}[2 sin(θ/2)cos²(θ/2) − (cos²(θ/2) − sin²(θ/2)) sin(θ/2)] = e^{iφ} sin(θ/2)[cos²(θ/2) + sin²(θ/2)] = e^{iφ} sin(θ/2). So |+n⟩ = cos(θ/2)|+z⟩ + e^{iφ} sin(θ/2)|−z⟩. For λ = −1, the orthogonal vector |−n⟩ = sin(θ/2)|+z⟩ − e^{iφ} cos(θ/2)|−z⟩ (which is |+n⟩ with θ → π − θ, φ → φ + π, i.e. the antipodal point, up to a global phase).

**Every state.** Take any normalised (a, b). Multiply by the global phase e^{−i arg a} so that a ≥ 0 is real. Then a² + |b|² = 1 with 0 ≤ a ≤ 1, so a = cos(θ/2) for exactly one θ in [0, π], and |b| = sin(θ/2) ≥ 0; write b = e^{iφ}|b|. (If a = 0, take θ = π and any φ.) So every state is |+n⟩ for some n.

**⟨σ⟩ = n.** With a = cos(θ/2) and b = e^{iφ} sin(θ/2):
⟨σ_z⟩ = |a|² − |b|² = cos θ;
⟨σ_x⟩ = a*b + b*a = 2 Re(a*b) = 2 cos(θ/2) sin(θ/2) cos φ = sin θ cos φ;
⟨σ_y⟩ = −i a*b + i b*a = 2 Im(a*b) = sin θ sin φ.
So ⟨σ⟩ = (sin θ cos φ, sin θ sin φ, cos θ) = n. (Checked numerically on random (θ, φ).)

**Uncertainty.** σ_x² = 1, so ⟨S_x²⟩ = ħ²/4 in every state, and ΔS_x² = (ħ²/4)(1 − n_x²); likewise ΔS_y² = (ħ²/4)(1 − n_y²). The claim ΔS_xΔS_y ≥ (ħ/2)|⟨S_z⟩| = (ħ²/4)|n_z| is, after squaring,

(1 − n_x²)(1 − n_y²) ≥ n_z².

Expand the left side: 1 − n_x² − n_y² + n_x²n_y² = n_z² + n_x²n_y², using n_x² + n_y² + n_z² = 1. This exceeds n_z² by n_x²n_y² ≥ 0. Equality holds when n_x = 0 or n_y = 0, for instance on the z axis (|+z⟩, where both sides are ħ²/4, as in the text). The right-hand side is the general relation with [S_x, S_y] = iħS_z: ½|⟨iħS_z⟩| = (ħ/2)|⟨S_z⟩|. (Checked on random states.)

## U29-P4, first part · Precession in a static field (gate)

**Set-up.** H = −γB S_z = −(γBħ/2)σ_z. Eigenstates |+z⟩, |−z⟩ with E₊ = −γBħ/2, E₋ = +γBħ/2.

**Evolution.** e^{−iHt/ħ} = Σ e^{−iE_n t/ħ}|n⟩⟨n| = diag(e^{+iγBt/2}, e^{−iγBt/2}). Applied to |+n⟩:

|ψ(t)⟩ = e^{iγBt/2} cos(θ/2)|+z⟩ + e^{−iγBt/2} e^{iφ} sin(θ/2)|−z⟩ = e^{iγBt/2}[cos(θ/2)|+z⟩ + e^{i(φ − γBt)} sin(θ/2)|−z⟩].

The front factor is a global phase. What remains is |+n(t)⟩ with θ unchanged and φ(t) = φ − γBt.

**Bloch vector.** By P3, ⟨σ⟩(t) = (sin θ cos(φ − γBt), sin θ sin(φ − γBt), cos θ). The tip moves on a circle of fixed latitude about the field (z), at angular speed γB, in the direction of decreasing φ for γ > 0. (Checked with `scipy.linalg.expm` at several t.)

**Comparison with the classical precession.** Classically dS/dt = γS × B. For B = Bẑ and S along x̂, x̂ × ẑ = −ŷ, so S moves towards −y: decreasing φ, angular speed γB. Same sense, same rate, same fixed angle to the field. The frequency equals the size of the splitting over ħ: |E₋ − E₊|/ħ = |γ|B. For the electron (γ < 0) E₋ − E₊ is negative and everything turns the other way, at |γ|B.

**Numbers quoted in the text.** |γ_e|/2π = 28.0 GHz/T; ħ|γ_e|·(1 T) = 1.16 × 10⁻⁴ eV; k_BT at 300 K = 0.0259 eV; ratio 0.0045 ≈ 1/220 ("about a two-hundredth"). 1 mW at 650 nm: 3.3 × 10¹⁵ photons/s. Stern–Gerlach estimate: μ_B = 9.27 × 10⁻²⁴ J/T, gradient 1000 T/m, F = 9.3 × 10⁻²¹ N, m = 1.79 × 10⁻²⁵ kg, a = 5.2 × 10⁴ m/s², v = √(3k_BT/m) = 548 m/s at 1300 K, t = 3.5 cm / v = 64 μs, ½at² = 0.105 mm.

The second part of U29-P4 (rotating field, rotating frame, Rabi formula, proton at 1.5 T) belongs to beat 5 and is not part of this pilot.
