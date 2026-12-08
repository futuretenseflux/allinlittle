---
id: R-AM-05
title: 'Networks, finance and mean-field models'
kind: field
hours: 22
requires: [S27, S30, T06.11]
destinations: [D-AM]
moves_used: [RANDOMIZE, SYMMETRIZE, DUALIZE, LOCALIZE, COMPUTE]
cast: [graphs, random-walk, gaussian-bell]
sources: ['Newman, Networks, 2nd ed., Oxford University Press, 2018', 'Shreve, Stochastic Calculus for Finance II: Continuous-Time Models, Springer, 2004', 'Follmer and Schied, Stochastic Finance: An Introduction in Discrete Time, 4th ed., de Gruyter, 2016', 'Gatheral, Jaisson and Rosenbaum, Volatility is rough, Quantitative Finance 18 (2018), arXiv:1410.3394', 'Battiston, Cencetti, Iacopini, Latora and coauthors, Networks beyond pairwise interactions: structure and dynamics, Physics Reports 874 (2020), arXiv:2006.01764']
---
# R-AM-05 Networks, finance and mean-field models

## Purpose
The reader can model dynamics on graphs, price a derivative from no-arbitrage, and pass from many interacting agents to a mean-field limit. The rung covers the applied domains of D-AM not treated elsewhere and prepares the reader for papers on network epidemics, rough volatility and mean-field games.

## Reader arrives knowing
- Stochastic integration, Ito's formula, Girsanov's theorem, Feynman-Kac (S27).
- Convex duality and the Fenchel transform (S30).
- Random walks, large deviations and the law of large numbers (T06.11).

## Narrative arc
- Hook: An option is a promise whose price is not an expected value under the real world but under a changed measure, and the change of measure is forced by the absence of free lunches.
- Stakes: The same pair of ideas, a graph and a stochastic process, describes a market, an epidemic and a neural population.
- Turn: Linear algebra of graphs (Laplacians, spectral gaps) governs consensus and synchronization; probability on graphs governs thresholds; martingales govern prices.
- Payoff: The Black-Scholes formula from replication, the epidemic threshold on a network from branching processes, and the empirical finding that volatility is rough.
- Cliffhanger: When $N$ agents interact through their average, the system collapses in the large-$N$ limit to one nonlinear Markov process.

## Beats
1. [RETURN:random-walk] Graph Laplacian: multiplicity of the zero eigenvalue, Fiedler value, consensus dynamics $\dot x=-Lx$, random walks on graphs and mixing, Kuramoto synchronization (L2).
2. [MOVE:RANDOMIZE] Random graphs with given degrees: the configuration model, giant component criterion $\langle k(k-1)\rangle>\langle k\rangle$ by branching processes, epidemic thresholds, the effect of heavy tails (L2). Hypergraphs and simplicial contagion (L1).
3. [MOVE:SYMMETRIZE] No-arbitrage: the binomial model, replication, risk-neutral probability, the fundamental theorems of asset pricing (L3 in the binomial model, L2 in general).
4. [MOVE:COMPUTE] Black-Scholes: geometric Brownian motion, hedging argument, the PDE, Feynman-Kac, the explicit formula by a Gaussian integral; Girsanov as the change to the risk-neutral measure (L3).
5. [NEW] Beyond Black-Scholes: local and stochastic volatility, the Heston model, implied volatility surface; rough volatility with Hurst exponent near $0.1$ (statement and the evidence of Gatheral-Jaisson-Rosenbaum; L1).
6. [MOVE:DUALIZE] Risk measures: convex and coherent measures, dual representation as a supremum over probability measures, entropic risk and CVaR (L2).
7. [MOVE:LOCALIZE] Mean-field limits: McKean-Vlasov equation, propagation of chaos by coupling, the idea of mean-field games and the master equation (L1).

## Problems
**P1** [forge · prove · tags: DOUBLE-COUNT] @beat-1 — For an undirected graph show the multiplicity of the eigenvalue $0$ of the Laplacian equals the number of connected components. *Why:* algebra reads off topology.
**P2** [forge · prove · tags: DYN-T-002] @beat-1 — Show $\dot x=-Lx$ on a connected graph converges to the average of $x(0)$, at rate the second smallest eigenvalue. *Why:* consensus as the first dynamics on a graph.
**P3** [wield · compute · tags: RANDOMIZE] @beat-2 — In a configuration model with degree law $p_k$ show the excess degree has mean $\langle k(k-1)\rangle/\langle k\rangle$ and that an epidemic with transmissibility $T$ has threshold $T_c=\langle k\rangle/\langle k(k-1)\rangle$. Compute it for Poisson and for a degree law with infinite second moment. *Why:* the role of heterogeneity in thresholds.
**P4** [forge · prove · tags: OBSTRUCT] @beat-3 — In a one-period binomial model with up factor $u$, down factor $d$ and rate $e^{r\Delta}$, show no arbitrage holds iff $d<e^{r\Delta}<u$, and price a call by replication. *Why:* the risk-neutral probability as a consequence of no free lunch.
**P5** [wield · compute · tags: COMPUTE, ANA-T-015] @beat-4 — Under $dS=\sigma S\,dW+rS\,dt$ in the risk-neutral measure, compute $e^{-rT}\mathbb E[(S_T-K)^+]$ by a Gaussian integral and recover the Black-Scholes formula. *Why:* the formula from first principles.
**P6** [wield · algorithm · tags: RANDOMIZE] @beat-5 — Simulate fractional Brownian motion with $H=0.1$ by Cholesky factorization, and estimate $H$ from the scaling of $\mathbb E|X_{t+\Delta}-X_t|^q$ in $\Delta$. *Why:* the estimator behind the empirical case for rough volatility.
**P7** [wield · compute · tags: DUALIZE] @beat-6 — For $\rho(X)=\tfrac1\gamma\log\mathbb E[e^{-\gamma X}]$ show convexity and monotonicity, and compute $\rho$ for $X\sim N(\mu,\sigma^2)$: $-\mu+\gamma\sigma^2/2$. *Why:* a convex risk measure with an explicit dual.

## Leaves the reader with
- Terms: graph Laplacian, Fiedler value, configuration model, giant component, no-arbitrage, risk-neutral measure, replication, implied volatility, rough volatility, convex risk measure, McKean-Vlasov equation, propagation of chaos.
- Results: Zero-eigenvalue multiplicity. Consensus convergence. Network epidemic threshold. Binomial and Black-Scholes pricing. Entropic risk of a Gaussian.

## Removal test
Without this rung, D-AM loses its networks and finance branches; D-PR and D-OC lose a worked path to mean-field models.

## Builder notes
Follow Newman for beats 1 and 2, Shreve for 3 and 4, Follmer-Schied for 6. Check at build time the status of rough-volatility claims against current literature; they are empirical modeling statements, not theorems. Treat this rung as optional in the ladder; a reader interested only in fluids, biology or inverse problems skips it.
