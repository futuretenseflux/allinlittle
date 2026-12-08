---
id: R-ML-05
title: 'Online learning, bandits and reinforcement learning'
kind: field
hours: 22
requires: [S29, S30]
destinations: [D-ML]
moves_used: [BOUND, EXTREMIZE, DUALIZE, FIX, RANDOMIZE, COMPUTE]
cast: [random-walk, graphs]
sources: ['Lattimore and Szepesvari, Bandit Algorithms, Cambridge 2020', 'Hazan, Introduction to Online Convex Optimization, Foundations and Trends in Optimization 2016, arXiv:1909.05207', 'Bubeck and Cesa-Bianchi, Regret analysis of stochastic and nonstochastic multi-armed bandit problems, arXiv:1204.5721', 'Agarwal, Jiang, Kakade and Sun, Reinforcement Learning: Theory and Algorithms, book draft, https://rltheorybook.github.io', 'Jin, Allen-Zhu, Bubeck and Jordan, Is Q-learning provably efficient?, NeurIPS 2018, arXiv:1807.03765', 'Foster, Kakade, Qian and Rakhlin, The statistical complexity of interactive decision making, arXiv:2112.13487']
---
# R-ML-05 Online learning, bandits and reinforcement learning

## Purpose
Learning from data that depend on past actions needs a different theory from learning from an i.i.d. sample. The reader learns regret as the right measure, proves the standard upper and lower bounds for experts, bandits and Markov decision processes, and sees the modern unification through the decision-estimation coefficient. The rung also supplies the theory behind policy gradient and exploration.

## Reader arrives knowing
- Convex optimization, mirror descent and online gradient descent at L2 (S30).
- Concentration inequalities and martingale methods (S29, T06.10); Azuma-Hoeffding.
- Markov chains and stationary distributions; fixed points by contraction (T06.11, T04.03).
- Zero-sum games and the minimax theorem (T09.13).

## Narrative arc
- Hook: a gambler faces $K$ slot machines with unknown payouts. Playing the best-looking one forever fails; playing at random wastes time. What is the best tradeoff?
- Turn: define regret against the best fixed arm; the optimal regret is $\sqrt{KT}$ up to logarithms, proved matched by an upper bound with optimism and a lower bound by a change-of-measure argument.
- Payoff: the same ideas, optimism and change of measure, extend to Markov decision processes and to policy gradient, and a single quantity characterizes the complexity of interactive learning.

## Beats
1. [NEW] Online convex optimization. Regret; online gradient descent with regret $O(GD\sqrt T)$; follow-the-regularized-leader and mirror descent with the Bregman divergence; the experts problem and Hedge with regret $\sqrt{(T\log N)/2}$; lower bounds by a random-walk argument; online-to-batch conversion. Kernel: regret telescopes against a potential function.
2. [MOVE:EXTREMIZE] Stochastic bandits. Explore-then-commit; UCB with regret $O(\sum_i\log T/\Delta_i)$ by concentration and a union bound; Thompson sampling (L2). Lower bound of Lai and Robbins by change of measure: $\liminf\mathrm{Regret}/\log T\ge\sum_i\Delta_i/\mathrm{KL}_i$; minimax $\sqrt{KT}$ lower bound by a two-point or Fano argument. Delta: the lower bound is Le Cam's method of S29 for sequential data.
3. [NEW] Adversarial and linear bandits. EXP3 with regret $O(\sqrt{TK\log K})$; importance weighting; linear bandits and LinUCB with regret $\tilde O(d\sqrt T)$ (L2); contextual bandits and the reduction to regression oracles (L1).
4. [MOVE:FIX] Markov decision processes. Value functions, Bellman equations as fixed points; value and policy iteration converge by contraction with factor $\gamma$; performance difference lemma; planning cost. Kernel: the Bellman operator is a $\gamma$-contraction in sup norm.
5. [NEW] Sample complexity with a generative model. The minimax rate $\tilde\Theta(SA/((1-\gamma)^3\varepsilon^2))$ samples (statement, with the plug-in proof idea, L2); tabular exploration: UCB-VI and optimistic Q-learning with regret $\tilde O(\sqrt{H^3SAT})$ (Jin et al.), L2; lower bounds by reduction to bandits.
6. [NEW] Policy gradient. The policy gradient theorem; gradient domination and global convergence in the tabular softmax case; failure with function approximation and the role of distribution shift (Agarwal-Kakade-Lee-Mahajan, L2).
7. [NEW] A unifying view. Function approximation: Bellman rank, eluder dimension (L1); the decision-estimation coefficient of Foster et al. as a necessary and sufficient measure for interactive learning (L1); games and no-regret dynamics (L2); preference learning and learning from human feedback (L1).

## Problems
**P1** [discover · compute · tags: RANDOMIZE] @beat-2 — Simulate $\epsilon$-greedy, explore-then-commit and UCB on a 10-armed Gaussian bandit and plot regret against $\log T$. *Why:* the reader sees the log and square-root regimes.
**P2** [forge · prove · tags: BOUND] @beat-1 — Prove the regret bound for Hedge with learning rate $\sqrt{8\log N/T}$ using a potential function. *Why:* the potential method in its simplest form.
**P3** [forge · prove · tags: BOUND, STA-T-021] @beat-2 — Prove UCB's regret bound by conditioning on the good event that all confidence intervals hold. *Why:* the template for all optimism proofs.
**P4** [forge · prove · tags: EXTREMIZE, STA-T-022] @beat-2 — Prove the $\Omega(\sqrt{KT})$ minimax lower bound via a change of measure between $K$ bandit instances. *Why:* the lower bound technique of S29 on interactive data.
**P5** [forge · prove · tags: FIX] @beat-4 — Show the Bellman optimality operator is a $\gamma$-contraction and that the greedy policy for $\varepsilon$-accurate $Q$ is $2\gamma\varepsilon/(1-\gamma)$-optimal. *Why:* the standard planning guarantee.
**P6** [wield · prove · tags: BOUND] @beat-6 — Prove the performance difference lemma, and use it to derive the policy gradient theorem. *Why:* the identity every policy-gradient proof uses.
**P7** [probe · counterexample · tags: STA-P-030] @beat-5 — Construct a MDP where a greedy exploration policy has regret linear in $T$ while UCB-style exploration has sublinear regret. *Why:* shows why exploration needs optimism, not just data.

## Leaves the reader with
- Terms: regret, experts, exploration-exploitation, optimism, UCB, importance weighting, Bellman operator, performance difference, policy gradient, decision-estimation coefficient.
- Results: Hedge and mirror descent regret; UCB regret and the Lai-Robbins bound (kernel: change of measure); contraction of the Bellman operator; global convergence of tabular policy gradient.

## Removal test
Without this rung D-ML cannot read bandit or reinforcement learning theory, and D-OC (stochastic control) and D-IT (sequential decision) lose a route into sequential learning.

## Builder notes
Follow Lattimore-Szepesvari chapters 7-8, 15-16 for beat 2-3; Hazan for beat 1; the RL theory book chapters 1-4 and 8 for beats 4-6; Foster et al. for beat 7. Pitfall: the horizon convention (discounted versus episodic) differs; fix one per beat. Check the generative-model sample-complexity statement against the source.
