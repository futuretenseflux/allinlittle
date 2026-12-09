---
id: D-AM
title: 'Applied mathematics and modeling'
arxiv: 'none (spans physics.flu-dyn, q-bio, math.AP, math.NA)'
msc: ['76', '74', '92', '35', '65', '60', '91']
ladder: [S22, S23, S24, S27, S30, R-AM-01, R-AM-02, R-AM-03, R-AM-04, F1, F2]
optional: [R-AM-05, S29, S34]
hours: 265
as_of: '2026-12'
---
# D-AM Applied mathematics and modeling

## Scope
Applied mathematics is defined by its questions, not its techniques. The aim is to model a piece of the world, say what the model predicts, prove that it makes sense, and compute with it. It has no arXiv category of its own: its work appears in `physics.flu-dyn`, `q-bio`, `math.AP`, `math.NA`, `math.OC`, `stat.ML` and `math.PR`. Five branches are covered here.
- *Continuum mechanics and fluids.* Derivation of the equations of fluids and solids, scaling regimes, turbulence, singularities and weak solutions.
- *Mathematical biology.* Epidemics, populations, excitable cells, pattern formation, and the calibration of models to data.
- *Inverse problems, imaging and data assimilation.* Recovering causes from effects: tomography, compressed sensing, weather and climate assimilation, cryo-electron microscopy, learned priors.
- *Multiscale methods and homogenization.* Effective equations for media with microstructure, from periodic composites to random environments.
- *Networks, finance and mean-field models.* Dynamics on graphs, pricing, many-agent limits (optional rung).

Neighboring destinations: D-AP (the theory of the PDE used here), D-NA (the numerical methods), D-PR (probability), D-OC (optimization and control), D-ML (learning), D-MP (many of the same questions with a physics emphasis), D-DS (dynamics).

## The ladder
Prerequisites from the trunk: T09.04 to T09.14 (Book 9 in full), T06.11 and T06.12 (law of large numbers, Gaussian processes) and T06.07, T06.08 (Fourier and measure theory for S22).
1. S22 Harmonic analysis: the real-variable toolkit (24 h): a prerequisite for S24 and the language of Fourier estimates throughout. A reader who goes only to inverse problems and biology might read the first half of S22 and skip S24; this ladder keeps S22 because S24 requires it.
2. S23 Nonlinear elliptic and parabolic equations (22 h): reaction-diffusion, regularity theory for homogenization, variational methods.
3. S24 Dispersive equations and fluids (24 h): the analytic theory of Euler and Navier-Stokes, the base for R-AM-01.
4. S27 Stochastic analysis (24 h): SDEs, Feynman-Kac, filtering, mean-field limits; needed by R-AM-02, 03, 04, 05.
5. S30 Convex optimization and first-order methods (20 h): regularization, compressed sensing, risk measures.
6. R-AM-01 Continuum mechanics and fluid modeling (22 h).
7. R-AM-02 Mathematical biology (22 h).
8. R-AM-03 Inverse problems, imaging and data assimilation (22 h).
9. R-AM-04 Multiscale methods and homogenization (22 h).
10. F1 Frontier map (about 20 h) and F2 Apprenticeship (40 h or more).

Optional: R-AM-05 (22 h, networks, finance and mean-field models); S29 for high-dimensional probability behind compressed sensing and learning; S34 for optimal transport in gradient-flow modeling. The ladder is a trunk with branches: a reader focused on one branch reads the shared rungs it needs and the corresponding field rung, not all four.

## Frontier seed
Every identifier below was opened on 2026-12-08 (arXiv abstract page, or Crossref record for DOIs: title, authors and abstract or date). The arXiv listing shows at most the first four authors, so long author lists are abbreviated.

### Landmark results
1. **Onsager's conjecture.** Isett (2016) proved the existence of nonconservative weak solutions of 3D Euler with Holder exponent just below $1/3$, arXiv:1608.08301; Buckmaster, De Lellis, Szekelyhidi and Vicol (2017) did so for admissible weak solutions, arXiv:1701.08678. Buckmaster and Vicol (2017) proved nonuniqueness of weak solutions of Navier-Stokes, arXiv:1709.10033.
2. **Finite-time singularities of Euler.** Elgindi (2019) proved blow-up of $C^{1,\alpha}$ solutions on $\mathbb R^3$, arXiv:1904.04795. Chen and Hou (2022) proved finite-time, nearly self-similar blow-up for 2D Boussinesq and 3D axisymmetric Euler with smooth data of finite energy and a boundary, arXiv:2210.07191.
3. **Learning to find singularities.** Wang, Lai, Gomez-Serrano and Buckmaster (2022) used physics-informed neural networks to find self-similar blow-up profiles for axisymmetric Euler, arXiv:2201.06780. Wang and coauthors (2025) reported the systematic discovery of unstable singularities, arXiv:2509.14185. These are computations, not yet proofs; they tell where to look.
4. **Quantitative stochastic homogenization.** Armstrong, Kuusi and Mourrat gave the monograph on quantitative homogenization and large-scale regularity (Springer, 2019, doi:10.1007/978-3-030-15545-2). Gloria and Otto (2015) obtained optimal rates and fluctuations of the corrector, arXiv:1510.08290; Gloria, Neukamm and Otto developed a regularity theory for random elliptic operators, arXiv:1409.2678.
5. **Machine-learned weather prediction.** Bi and coauthors' Pangu-Weather (2022, Nature 2023, doi:10.1038/s41586-023-06185-3; arXiv:2211.02556); Lam and coauthors' GraphCast, arXiv:2212.12794; Kochkov and coauthors' NeuralGCM, a hybrid of a differentiable dynamical core with learned physics (Nature 2024, doi:10.1038/s41586-024-07744-y; arXiv:2311.07222); and GenCast, a probabilistic diffusion-based model reported to have greater skill than ECMWF's ensemble, Price and coauthors, arXiv:2312.15796.
6. **Mathematics of cryo-electron microscopy.** Singer's survey of the mathematical principles, arXiv:1803.06714. Bandeira, Blum-Smith, Kileel, Perry and coauthors proved matching upper and lower bounds on the sample complexity of orbit recovery under group actions, tied to invariant theory, arXiv:1712.10163 (published in Applied and Computational Harmonic Analysis 66, 2023).
7. **Epidemic modeling after 2020.** Flaxman and coauthors estimated the effects of non-pharmaceutical interventions on COVID-19 in Europe (Nature, 2020, doi:10.1038/s41586-020-2405-7). Britton, Ball and Trapman (Science, 2020, doi:10.1126/science.abc6810) showed a mathematical model in which population heterogeneity lowers the herd-immunity threshold.
8. **Learned priors for inverse problems.** Song, Sohl-Dickstein, Kingma, Kumar and coauthors, score-based generative modeling through SDEs, arXiv:2011.13456; Chung, Kim, McCann, Klasky and coauthors, diffusion posterior sampling for noisy inverse problems, arXiv:2209.14687. The review: Arridge, Maass, Oktem and Schonlieb, Acta Numerica 28 (2019), doi:10.1017/S0962492919000059.
9. **Learning solution operators.** Kovachki, Li, Liu, Azizzadenesheli and coauthors, Neural operator: learning maps between function spaces, arXiv:2108.08481; Raissi, Perdikaris and Karniadakis on physics-informed neural networks (J. Comput. Phys. 378, 2019, doi:10.1016/j.jcp.2018.10.045).
10. **Rough volatility.** Gatheral, Jaisson and Rosenbaum, Volatility is rough (Quantitative Finance, 2018, doi:10.1080/14697688.2017.1393551; arXiv:1410.3394).
11. **Beyond pairwise networks.** Battiston, Cencetti, Iacopini, Latora and coauthors, Networks beyond pairwise interactions: structure and dynamics (Physics Reports 874, 2020, arXiv:2006.01764).

### Active programs and open problems
- Global regularity of 3D Navier-Stokes (Clay problem) [statement from memory, not opened]. Boundary-free singularity formation for Euler and Navier-Stokes: the abstract of arXiv:2509.14185 states that unstable singularities are hypothesized to play a role there.
- The sharp regularity at which weak solutions of Euler conserve energy, and which flows turbulence picks (admissibility, selection).
- Rigorous status of computer-found blow-up profiles: from numerical profile to proof, and for the unstable ones.
- Optimal rates and fluctuations for homogenization with correlated, degenerate or high-contrast coefficients; nonlinear and non-uniformly elliptic cases.
- Reliability and uncertainty quantification of machine-learned forecasts, long-time stability and extremes.
- Sample complexity and algorithms for cryo-EM with continuous heterogeneity, and for orbit recovery in general.
- Identifiability, uncertainty and decision-making in epidemic models, including network and behavioral feedback.
- Calibration and microscopic foundations of rough volatility; higher-order network dynamics; mean-field games.

### On-ramps
- Majda and Bertozzi, Vorticity and Incompressible Flow, Cambridge, 2002; De Lellis and Szekelyhidi, The $h$-principle and the equations of fluid dynamics, arXiv:1111.2700.
- Murray, Mathematical Biology I and II, Springer; Diekmann, Heesterbeek and Britton, Mathematical Tools for Understanding Infectious Disease Dynamics, Princeton, 2013.
- Stuart, Inverse problems: a Bayesian perspective, Acta Numerica 19 (2010), doi:10.1017/S0962492910000061; Arridge et al. above; Singer, arXiv:1803.06714.
- Armstrong, Kuusi and Mourrat, the monograph above; Pavliotis and Stuart, Multiscale Methods, Springer, 2008.

### Where the field talks
arXiv `math.AP`, `math.NA`, `physics.flu-dyn`, `q-bio.PE` and `q-bio.QM`, `math.OC`, `stat.ML`; journals SIAM Review, SIAM Journal on Applied Mathematics, Journal of Fluid Mechanics, Archive for Rational Mechanics and Analysis, Inverse Problems, Journal of Mathematical Biology, Acta Numerica [from memory]; the ICIAM congress, held every four years, and SIAM annual meetings [from memory]; Oberwolfach workshops.

## F1 Frontier map: instructions for this field
Search the listings named above for the last 24 months, with the SIAM Review and Acta Numerica surveys, the ICM 2026 proceedings and prize citations, and the ICIAM 2023 and 2027 programs [from memory]. Cover at least these threads: singularities and weak solutions in fluids, with the role of computers; weather and climate modeling with machine learning; learned priors and neural operators in inverse problems; quantitative homogenization; epidemic modeling and inference; cryo-EM and orbit recovery; rough volatility and mean-field games. Re-verify items 1 to 11, and in particular whether the unstable-singularity computations (item 3) have been turned into proofs. Tie each technique to a rung: weak solutions and cascade to R-AM-01, final size and Turing to R-AM-02, regularization and filters to R-AM-03, correctors to R-AM-04. State clearly which results are theorems, which are computer-assisted proofs, and which are empirical.

## F2 Apprenticeship: candidate papers and starter questions
Candidate papers (check current versions):
- Chen and Hou, arXiv:2210.07191 (stable nearly self-similar blow-up). Reproduce the ansatz and the weighted energy estimate on a model, such as the Constantin-Lax-Majda model [unverified], and find where the boundary is used.
- Gloria and Otto, arXiv:1510.08290. Reproduce the corrector estimate in the simplest setting, i.i.d. coefficients on $\mathbb Z^d$ with a spectral gap; a one-dimensional version is the reader's first task.
- Bandeira et al., arXiv:1712.10163. Reproduce the cyclic-shift case: the bispectrum recovers a generic signal, the power spectrum does not.
- Britton, Ball and Trapman (Science 2020). Reproduce the heterogeneous-susceptibility calculation of the herd-immunity threshold and compare with the homogeneous one.

Starter exercises (none were searched for novelty; treat all as likely known):
1. Compute the herd-immunity threshold for gamma-distributed susceptibility with a given coefficient of variation; compare with $1-1/R_0$. Known type.
2. Solve a one-dimensional random-conductivity problem numerically and compare the observed corrector fluctuation with the central-limit prediction of R-AM-04, P6. Known type.
3. Run a 2D Euler or Boussinesq simulation from a Luo-Hou-type initial condition and measure the growth rate of vorticity at the boundary. Probably known; the exercise is to see what resolution is required.
4. Compare Tikhonov, truncated SVD and a learned denoiser on a one-dimensional deconvolution problem and plot error against noise. Known type.
5. Write a diffusion-based posterior sampler for a toy linear inverse problem with a Gaussian-mixture prior; check against the exact posterior. Probably known.

## Honest notes
- Applied mathematics has no single frontier. The ladder gives breadth and four field rungs; no reader reaches the frontier of all five branches in 265 hours. F1 asks the reader to choose.
- The skeleton lists S23, S24, S27 and S30 for D-AM, with S27 and S30 marked light. S24 requires S22, which was not in D-AM's shared-rung row; S22 is added, which makes the ladder 24 hours longer. Readers with no wish for dispersive theory can drop S22 and S24 and pass R-AM-01 only as modeling, reading its Navier-Stokes beats from S24's statements.
- The skeleton's fifth topic (networks, finance, other domains) is written (R-AM-05) but kept optional.
- Machine-learned methods (weather prediction, neural operators, learned priors) are covered by statements and by F1, not by a rung: the field is moving faster than a rung can be fixed. The literature on learned solvers lacks theorems on reliability.
- Not covered: numerical analysis proper (see D-NA), optimization and control (D-OC), dynamical systems and chaos, kinetic theory, solid mechanics beyond linear elasticity, geophysical fluid dynamics, combustion and reacting flow, mathematical neuroscience beyond excitable cells.
- Not opened: the Clay problem statement, the ICM and ICIAM programs, journal versions of cited preprints. Items marked from memory or unverified were not checked.
