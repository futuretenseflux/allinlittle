# Canopy batch G14: D-NA and D-OC

Files: rungs R-NA-01 to R-NA-05, R-OC-01 to R-OC-04 in `04-units/rungs/`; destinations `D-NA-numerical-analysis.md` and `D-OC-optimization-and-control.md` in `04-units/destinations/`. `tools/validate_canopy.py` on all 11: 0 errors, 0 warnings.

## (a) Trunk gaps
- R-NA-01 uses differential forms and Hodge theory (T08.08) and needs Aubin-Nitsche duality and a posteriori estimates, which T09.12 and T09.07 do not teach (built in the rung). Clement interpolation is assumed as a statement.
- R-NA-03 uses T08.09 for symplectic structure; T09.12 only lists symplectic integrators at L2. The rung re-derives the quadratic-invariant criterion.
- R-NA-05 needs Gaussian measures on Hilbert spaces (covariance of trace class). The trunk skeleton has Gaussian measure only through T06.09 (characteristic functions); if the trunk does not treat Gaussian measures on infinite-dimensional spaces, the builder must add a short bridge (about 2 hours).
- R-OC-03 beat 5 and R-OC-04 beat 3 define viscosity solutions; the trunk (T09.08) and S23 mention them only briefly. R-OC-04 treats them at L3 for the definition and L2 for uniqueness; S23 is not listed as required.
- R-OC-01 assumes Rademacher's theorem (T06.08 or T09.07 presumably); not checked.
- Optimal control (Pontryagin at L2-L3, LQR and Riccati) is built in R-OC-03 from the L1 trunk coverage (T09.13), as the task said. Items APM-C-073 to APM-C-076, APM-T-017 and APM-P-011 are first taught at depth here.

## (b) Canopy skeleton remarks
- D-NA topics: I separated "high-dimensional approximation and learning-based solvers" from "inverse problems and UQ" (R-NA-04 and R-NA-05), giving five field rungs. Prerequisites differ.
- S23 listed as "light" for D-NA; I made it optional.
- D-OC topic "control of PDE and shape optimization" has no rung: it needs Carleman estimates and shape derivatives, which no shared rung gives. It is treated as an F1 extension. If the orchestrator wants it, a sixth rung (about 22 hours, requires R-OC-03 and S23) is the natural addition, or a shared rung on control of PDE.
- Stochastic control and mean-field games were combined in R-OC-04. S34 optional.
- R-OC-01, R-NA-04 and R-NA-05 have extra destinations in their front matter (D-ML, D-AM, D-ST, D-PR, D-DS, D-CS, D-CO) because they are plausible neighbors; the skeleton may want to list them as used by those destinations.

## (c) Claims not verified
Verified by opening arXiv abstract pages: 0906.4325, 0909.4061, 2002.01387, 2302.11474, 2207.06503, 1910.03193, 2010.08895, 2108.08481, 1706.04702, 1807.01212, 2210.07191, 2305.05660, 2509.14185, 2105.04026, 1202.0709, 1302.6989, 2203.00671, 2309.16629, 1810.07896, 2303.14605, 1006.2814, 1311.2369, 1411.6317, 1604.03084, 1710.11606, 1703.00887, 2309.07879, 1509.02505, 1306.0895, 1803.00567, 1710.01688, 2211.09619. ICM 2026 items from the EPFL, SFU and FAU news pages.
Not verified (seen only in search listings or from memory):
- Higham-Mary Acta Numerica 31 (2022) and Stuart Acta Numerica 19 (2010): existence confirmed by search results, page numbers from memory.
- Journal publication details of the Chen-Hou papers (the second is in SIAM per a search result, not opened); the preprints have 2026 revisions.
- The exact running time of Reis-Rothvoss, the exact statement of the silver stepsize result, Buffa's ICM section, 2027 meeting dates.
- Textbook details (editions, publishers) in `sources` lists are from memory; builders must check. HMT expected-error constant stated in R-NA-02 beat 4 is from memory and flagged for checking.
- All "[from memory]" open-problem statements in the two destination files.
