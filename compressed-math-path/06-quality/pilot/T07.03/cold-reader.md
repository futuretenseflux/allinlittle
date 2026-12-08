unit: T07.03   builder: not stated to reader   reader: claude-haiku-5-5   words: 10,921 (gate excluded)
stuck points: U 1, S 1, C 8, J 0, A 4, N 1, F 1   (16 total; 1.46 per 1,000 words)
problems: 11 of 11 solved (P1 solved analytically: the conjecture w(1)-w(0) = 2 pi i n(gamma,0) follows from e^{w(1)}=e^{w(0)} and deformation; the instrument check was not run, since the reader has no instrument)
pass mark: fails (F, U and N present)
most serious: F at the sentence "a space has a universal cover only if it is locally path-connected and semilocally simply connected". The comb space is contractible, hence path-connected and simply connected, and not locally path-connected; the identity map is a covering, so the comb space is its own universal cover. The unit's own lifting section needs local path-connectedness for the lifting criterion, not for existence of covers.
second: A at "they are also exactly the points a branch cut must start from". The log example in the same paragraph has its cut starting at 0, and 0 is stated not to be a branch point ("nothing can be filled in over 0").
third: U at "(L2)", with L1 and L2 used throughout (lines 60, 196, 218-228, 240, 268, 292, 298) and never defined.
clearest passage: the uniqueness of lifts (the paragraph beginning "Uniqueness comes first"). It splits the agreement set into A and its complement, names the open sets and the sheet in each case, and needs nothing beyond the definition of covering and connectedness.
notes (not counted): problems are numbered out of order (P3 before P1; P10 before P6). Several proofs end by repeating their kernel sentence (for example, the no-retraction and Brouwer proofs), which reads as a paste artifact.
log:
  [U] "The following statement (L2) captures the pattern."  -- L1/L2 labels are never introduced; the reader cannot tell what they mark (sketched proof, depth, or an external fact).
  [N] "there are $\sigma(n)=\sum_{d\mid n}d$ of them"  -- sigma is a path in the lifting section and a permutation at the deck-group paragraph; the divisor-sum reuse should use another letter.
  [A] "A polynomial $p(z)=z^n+a_{n-1}z^{n-1}+\dots+a_0$"  -- p has been the covering map since the definition; the theorem rebinds p to a polynomial with no warning.
  [A] "the winding number $n(\gamma,a)$ is the degree of the loop $(\gamma-a)/|\gamma-a|$"  -- degree was defined (line 108) only for loops at 1; this loop is at a general point, and the reader must go to the map definition to see that it applies.
  [A] "Lift to $\mathbb{R}$; the endpoint is an integer, fixed under homotopy lifting, additive under concatenation."  -- kernel sentence repeated as the last line of the proof that deg is injective; it reads as an extra step.
  [A] "they are also exactly the points a branch cut must start from"  -- contradicted by the log example in the same paragraph, where the cut starts at 0, which the text says is not a branch point.
  [C] "Brouwer holds for every space homeomorphic to the disc, the country of the opening included, provided its outline is a disc's."  -- the opening says only "a blob with no lakes"; nothing links "no lakes" to being a disc, and "outline is a disc's" is undefined.
  [C] "Degree separates maps completely: it is unchanged by deformation and determines the map up to deformation."  -- the second half is what P4(b) asks the reader to prove; it is stated as fact before the proof and is not marked as stated without proof.
  [C] "which cannot cover $\mathbb{R}^{n+1}$ when $n+1\ge3$"  -- the fact that finitely many proper subspaces cannot cover R^{n+1} is used without statement or proof.
  [C] "conversely any such permutation extends edge by edge to a deck transformation"  -- no argument that the extension is a homeomorphism of the cover; P7(b)(ii) needs it to get Z/3.
  [C] "Orbit-stabilizer, which you know from T05.02, now yields the first counting theorem."  -- orbit-stabilizer is not among the listed results of T05.02; the reader must be given it.
  [C] "there are spaces (L1: comb-like and oscillating subsets of the plane) on which the criterion fails without it"  -- the claimed counterexample is named but not given.
  [C] "Both exist exactly when $p_*\pi_1(\tilde X,\tilde x_0)=p_*\pi_1(\tilde X,\tilde x_1)$"  -- the lifting criterion is applied to the cover itself, which needs it to be locally path-connected; this is not stated.
  [C] "the absolute Galois group carries a topology of its own, while $\pi_1$ is a plain group"  -- the topology is not identified; the remark is not used later, but it is unexplained.
  [S] "the part of it already lifted is the union of its left and bottom edges"  -- for squares in the bottom row or the first column, the bottom or left edge is on the grid boundary and not yet lifted; the lifted part is then a single edge. Connectedness still holds, so the argument survives, but the description is wrong.
  [F] "a space has a universal cover only if it is locally path-connected and semilocally simply connected"  -- false: the comb space is a counterexample (contractible, not locally path-connected), and the identity map is a covering that is its own universal cover.
