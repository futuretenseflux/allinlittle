# Feasibility results: generative models, RL and search (G1-G9)

Hardware: Intel(R) Xeon(R) Processor @ 2.10GHz (from /proc/cpuinfo), 2 cores / 7 GB RAM on the machine, runs restricted to 1 thread (OMP_NUM_THREADS=1, MKL_NUM_THREADS=1, torch.set_num_threads(1)). Python 3, numpy 2.5.3, torch 2.15.0+cpu.
Wall-clock = whole `python3 script.py` process, measured with `date` before/after.

## G1. Search on a grid maze

- Script: `g1_maze_search.py` (pure Python)
- Final configuration: 40x40, ~20% walls, open cells cost 1 (85%) or 5 (15%) to enter; corner to corner; 5 seeds. A* heuristic = Manhattan distance (admissible, min cell cost 1).
- Wall-clock: 0.08 s (whole process, 5 mazes x 3 algorithms)
- Evidence (path cost / nodes expanded):

| seed | BFS cost / exp | UCS cost / exp | A* cost / exp |
|---|---|---|---|
| 0 | 154 / 1273 | 84 / 1267 | 84 / 760 |
| 1 | 130 / 1251 | 80 / 1250 | 80 / 482 |
| 2 | 118 / 1309 | 90 / 1309 | 90 / 1091 |
| 3 | 118 / 1300 | 80 / 1284 | 80 / 497 |
| 4 | 150 / 1259 | 90 / 1259 | 90 / 939 |
| total exp | 6392 | 6369 | 3769 (A*/UCS = 0.59) |

  A* cost equals UCS cost on every seed (asserted); BFS cost is 1.3-1.8x higher.
- Lesson visible: yes
- Failed first: the existing script (costs uniform 1..9) gave A* 1278 vs UCS 1280 expansions (seed 0), 1296 vs 1296, 1309 vs 1309 (seeds 1, 2): Manhattan x 1 is far too weak when the mean cell cost is 5. Costs "70% 1, 30% 2..9" gave A* 1101/1001/801 vs UCS 1252/1249/1274. Chose 85%/15% cost 1/5. Saving varies a lot by seed (0.38x to 0.83x).

## G2. Tic-tac-toe: minimax, alpha-beta, MCTS

- Script: `g2_tictactoe_mcts.py` (pure Python)
- Final configuration: full-game search from the empty board; MCTS = UCT (c=1.4), random rollouts, no evaluation function, move = most-visited child; opponent = memoised minimax choosing randomly among optimal moves; 50 games per budget, MCTS alternates X/O; budgets 10/50/200/1000 simulations per move; seed 0.
- Wall-clock: 3.5 s total
- Evidence:
  - Minimax: value 0, 549,946 nodes, 0.80 s. Alpha-beta: value 0, 18,297 nodes, 0.03 s (30x fewer nodes).
  - MCTS vs perfect player, 50 games (draw / MCTS win / MCTS loss):
    - 10 sims: 18 / 0 / 32 (draw rate 0.36), 0.0 s
    - 50 sims: 30 / 0 / 20 (0.60), 0.1 s
    - 200 sims: 41 / 0 / 9 (0.82), 0.3 s
    - 1000 sims: 48 / 0 / 2 (0.96), 2.1 s
- Lesson visible: yes
- Failed: nothing; first configuration worked.

## G3. Gridworld MDP: value iteration vs Q-learning

- Script: `g3_gridworld.py` (NumPy; episodes as argv, default 20000)
- Final configuration: 6x6, 5 walls, goal +1, pit -1, step reward -0.04, gamma 0.95, slip 0.2 (0.1 to each perpendicular side); 29 non-terminal states. Q-learning: epsilon-greedy eps=0.2, step size 1/N(s,a)^0.6, exploring starts (random non-terminal start), max 200 steps/episode, seed 0.
- Wall-clock (whole process): 0.20 s (2,000 episodes), 0.90 s (20,000), 4.3 s (100,000). Value iteration alone: 43 sweeps, 0.001 s.
- Evidence:

| episodes | max abs(Q-Q*) all visited (s,a) | same, (s,a) visited >=100 times | max abs(V-V*) | greedy action optimal |
|---|---|---|---|---|
| 2,000 | 0.339 | 0.121 (30/116 pairs) | 0.159 | 27/29 (0.931); worst loss 0.038 |
| 20,000 | 0.161 | 0.123 (108/116 pairs) | 0.050 | 29/29 (1.000) |
| 100,000 | 0.066 | 0.066 (116/116 pairs) | 0.011 | 29/29 (1.000) |

  The printed greedy-policy arrow maps from value iteration and from Q-learning (20k and 100k episodes) are identical. ("Matches" = learned argmax is an optimal action under Q*, ties allowed.)
- Lesson visible: yes (policies agree fully at 20k episodes; Q values approach Q* more slowly, with the largest errors on rarely tried actions)
- Failed: nothing; first configuration worked. Value iteration's quick convergence (43 sweeps to 1e-10) was checked against 3000 forced sweeps (difference 7.5e-11).

## G4. REINFORCE on CartPole, without vs with baseline

- Scripts: `g_cartpole.py` (hand-written CartPole dynamics, 37 lines, classic cart-pole equations, Euler step, 200-step cap) + `g4_reinforce.py` (torch)
- Final configuration: policy MLP 4-32-2 (tanh); baseline = separate value MLP 4-32-1 trained jointly with MSE on reward-to-go; Adam lr 1e-2, gamma 0.99, one update per episode, no return normalisation in either variant; solved = mean return of last 20 episodes >= 195; cap 1000 episodes; seeds 0, 1, 2.
- Wall-clock: 19.1 s for all 6 runs (1.3-5.2 s per run)
- Evidence (episodes to solve; mean of last 20 returns at episodes 100/200/300/500):
  - No baseline, seed 0: solved at 507 (14 / 37 / 87 / 180)
  - No baseline, seed 1: not solved in 1000; collapsed, return 9 from ep 100 to 1000
  - No baseline, seed 2: solved at 865 (9 / 10 / 29 / 74)
  - Baseline, seed 0: solved at 124 (169 at ep 100)
  - Baseline, seed 1: solved at 278 (10 / 110)
  - Baseline, seed 2: solved at 174 (60 at ep 100)
- Lesson visible: yes (baseline 124/278/174 episodes vs 507/never/865). Only 3 seeds; variance itself was not measured directly, only learning speed.
- Failed: nothing; first configuration worked.

## G5. DQN on CartPole, with and without target network

- Script: `g5_dqn.py` (torch; uses `g_cartpole.py`)
- Final configuration: Q-net MLP 4-64-64-2 (ReLU); replay buffer 50k (holds everything), batch 64, warm-up 1k steps, one update per env step, Huber loss, Adam lr 1e-4, gamma 0.99, epsilon 1.0 -> 0.05 linearly over 10k steps, hard target sync every 500 steps; 30k env steps; time-limit ends not treated as terminal. Checkpoint = mean greedy return over 10 evaluation episodes every 3k steps (max 200). Ablation = targets bootstrapped from the online net. Seeds 0, 1, 2.
- Wall-clock: 183.7 s for all 6 runs (about 30 s each)
- Evidence (greedy return at 3k, 6k, ..., 30k steps; max Q over 100 start states at the end):
  - Target net, seed 0: 10, 190, 178, 152, 183, 159, 144, 156, 173, 154; max Q 47.5
  - Target net, seed 1: 10, 148, 130, 113, 114, 101, 107, 121, 118, 143; max Q 47.3
  - Target net, seed 2: 28, 155, 191, 200, 196, 198, 200, 152, 154, 193; max Q 46.9
  - No target net, seeds 0/1/2: 9 or 10 at every checkpoint; max Q 96,487 / 103,748.6 / 94,920.2 (values diverged; true discounted return is at most 100)
- Lesson visible: yes for the ablation (without a target net Q-values blow up and the agent never learns). Partly for DQN itself: with the target net it learns quickly (150-190 by 6k steps) but does not stay at 200; returns wobble between 101 and 200.
- Failed:
  1. lr 1e-3, sync 500, buffer 20k: target net peaked early (192/193/200 at 3k-9k for seed 0) then decayed to ~60-124 by 30k (seed 0 end 99, seed 1 end 61, seed 2 end 90); no-target 9 at every checkpoint.
  2. lr 5e-4, sync 1000, buffer 50k: target net ends 101/109/144 (peaks 178/196/195); no-target 9 everywhere with max Q 1.4e7-1.7e7.
  3. Final lr 1e-4 / sync 500 is the most stable of the three. Rerunning target-net seeds gave identical numbers (deterministic on 1 thread).

## G6. AlphaZero in miniature on tic-tac-toe

- Script: `g6_alphazero_ttt.py` (torch; imports game rules and the perfect player from `g2_tictactoe_mcts.py`; argv = iterations, default 30)
- Final configuration: policy-value MLP 18-64-64 -> 9 logits + tanh value; MCTS with PUCT (c=1.5), net value at leaves (no rollouts), 50 simulations/move, Dirichlet(0.5) noise 25% at root in self-play, first 3 moves sampled from visit distribution; 25 self-play games per iteration, buffer 5000 positions, 100 Adam steps (lr 3e-3, batch 128) per iteration on cross-entropy to visit distribution + MSE to outcome. Evaluation: 50 games vs perfect minimax (random among optimal moves), alternating sides; raw net = argmax of policy over legal moves; net+MCTS = 50 sims, most-visited move.
- Wall-clock: 22.8 s (30 iterations, default); 67.4 s (100 iterations)
- Evidence (draw / win / loss vs perfect player, 50 games):

| stage | raw net (no search) | net + MCTS(50) |
|---|---|---|
| before training | 7 / 0 / 43 | 36 / 0 / 14 |
| after 10 iters (7 s) | 44 / 0 / 6 | 48 / 0 / 2 |
| after 20 iters | 44 / 0 / 6 | 48 / 0 / 2 |
| after 30 iters (21 s) | 47 / 0 / 3 | 49 / 0 / 1 |
| after 50 / 100 iters (100-iter run) | 47 / 0 / 3 | 49 / 0 / 1 |

  Training losses at iter 10/20/30: policy CE 1.069/0.946/0.776, value MSE 0.147/0.078/0.045.
- Lesson visible: yes (search beats the raw net at every stage; the raw net climbs from 7 to 47 draws by imitating search). Plateaus at 47 and 49 draws; never reached 50/50 within 100 iterations.
- Failed: nothing; first configuration worked.

## G7. DDPM and flow matching on two moons

- Script: `g7_diffusion_flow.py` (torch, matplotlib; argv = training steps, default 20000). Output: `g7_samples.png` (real / DDPM / flow matching, 2000 points each, from the 20k-step run).
- Final configuration: two moons generated by hand (noise 0.08, scaled 1.5x); same MLP for both: (x, sin/cos time features at 5 frequencies) -> 128-128-128 (SiLU) -> 2; Adam lr 1e-3 cosine-decayed, batch 256 fresh samples per step, 20,000 steps. DDPM: T=100, linear betas 1e-4..0.15 (alpha-bar at T = 3.7e-4), epsilon prediction, ancestral sampler. Flow matching: x_t = (1-t) noise + t data, regress velocity (data - noise), 100 Euler steps. Metrics on 2000 vs 2000 points: energy distance and squared MMD (Gaussian kernel width 0.1).
- Wall-clock: 68.3 s whole script (DDPM train 33.3 s, sample 0.18 s; flow matching train 30.9 s, sample 0.18 s). At 5000 steps: 22.4 s.
- Evidence:

| samples vs real | energy distance | MMD (bw 0.1) |
|---|---|---|
| real vs real (baseline) | 0.0011 | 0.0010 |
| N(0, I) noise vs real | 0.0653 | 0.0141 |
| DDPM, 5k steps | 0.0089 | 0.0085 |
| flow matching, 5k steps | 0.0052 | 0.0057 |
| DDPM, 20k steps | 0.0055 | 0.0015 |
| flow matching, 20k steps | 0.0137 | 0.0013 |

  PNG at 20k steps: both models draw two clean crescents, with a few stray points between them.
- Lesson visible: yes (both close the gap from noise to the real-vs-real level, clearest in MMD and the PNG). Caveat: energy distance did not fall consistently with training (flow matching 0.0052 at 5k, 0.0137 at 20k) even though the samples look sharper; MMD and the picture are the better evidence.
- Failed / changed:
  1. First run: time input (t, cos(pi t)), DDPM betas 1e-4..0.05 (alpha-bar at T = 0.08, so x_T was not pure noise), 5k steps: energy DDPM 0.0031, flow 0.0033, but PNG showed blurry clouds, DDPM worst.
  2. Betas 1e-4..0.15, same net, 5k steps: energy DDPM 0.0057, flow 0.0033 (PNG not inspected).
  3. Sinusoidal time features + MMD metric, 5k steps (table above): PNG still blurry clouds with the crescents only faintly visible, DDPM worse than flow matching. Going to 20k steps (final) was what made the crescents sharp.

## G8. Toy model of superposition + sparse autoencoder

- Script: `g8_superposition_sae.py` (torch; argv = feature probability, dictionary size, L1; defaults 0.05, 40, 0.3)
- Final configuration: 20 features, each on with prob 0.05, magnitude U(0,1); toy model h = W x (W is 5x20), x' = ReLU(W^T h + b), equal importance, Adam 3e-3, 10k steps, batch 1024. SAE on h: 40 atoms, z = ReLU(W_enc h + b_enc), h' = D z with unit-norm atoms, no decoder bias, encoder initialised as D^T, loss = squared error + 0.3 x L1(z), Adam 3e-3, 20k steps, batch 1024. Recovered = some atom with cosine > 0.9 to the true direction W[:, i].
- Wall-clock: 26.9 s (toy model 6.8 s, SAE 18.4 s)
- Evidence: the toy model stores all 20 features (20/20 columns with norm > 0.5) in 5 dims, recon loss 0.096; feature directions have pairwise cosines from -0.68 to 0.33 (superposition). SAE recovers **20/20** feature directions (best cosine 1.0 for every feature); fraction of variance unexplained 0.148; 3.25 active atoms per input on average; 33 of 40 atoms alive.
- Lesson visible: yes, but only with a strong L1. The result depends sharply on the L1 weight (same final script): L1 0.1 recovered 5/20 (FVU 0.017, 5.14 active atoms); L1 0.3 recovered 20/20 (FVU 0.148); L1 1.0 recovered 20/20 (FVU 0.474, 0.82 active atoms). A learner needs to be told to sweep L1.
- Failed:
  1. Learned decoder bias, random encoder init, L1 3e-3, dict 40: 4/20 recovered (about 5.7 atoms active per input, FVU 0.000).
  2. Same with L1 0.03: 5/20; L1 0.1: 3/20; dict 20 with L1 0.03: 2/20.
  3. Tied encoder init: 5/20 at L1 0.03 (p=0.05) and 5/20 at p=0.02.
  4. Removing the decoder bias: 8/20 at L1 0.03; 5/20 at L1 0.003. A scratch sweep then found L1 0.3 and 1.0 give 20/20; dict 100 with L1 0.1 and lr 1e-3 gave 8/20.

## G9. Bandits; k-means + EM for a Gaussian mixture

- Script: `g9_bandits_em.py` (NumPy, vectorised over the 200 runs)
- Final configuration: 10-armed Bernoulli bandit, arm means U(0,1) drawn fresh per run, 2000 steps, 200 runs, seed 0. Epsilon-greedy eps=0.1 (each arm once first); UCB1 with sqrt(2 ln t / n); Thompson with Beta(1,1) priors. Regret = sum of (best mean - chosen arm's mean). Blobs: 600 points from two 2-D Gaussians (means (0,0), (3,2)); k-means (k=2) then EM for a 2-component full-covariance GMM started at the k-means centres, 100 iterations.
- Wall-clock: 0.50 s total (bandits 0.06 / 0.06 / 0.28 s; k-means + EM 0.01 s)
- Evidence:

| policy | regret t=100 | t=500 | t=2000 (sd over runs) |
|---|---|---|---|
| eps-greedy (0.1) | 12.1 | 34.4 | 103.0 (34.0) |
| UCB1 | 27.3 | 86.4 | 184.6 (24.3) |
| Thompson | 13.4 | 23.4 | 32.4 (16.7) |

  k-means converged in 5 iterations, centres (2.94, 1.92) and (-0.09, -0.02). EM log-likelihood -2017.32 -> -1821.83 over 100 iterations; 0 decreases larger than 1e-9; smallest step -9.1e-13 (rounding after convergence). EM weights 0.496/0.504, means (3.02, 1.96) and (0.07, 0.09).
- Lesson visible: yes for Thompson (lowest regret, flattening curve) and for EM monotonicity. Partly for UCB: textbook UCB1 has the highest regret here at 2000 steps (its exploration bonus is too large for this horizon), so it does not beat eps-greedy. A learner would need a smaller bonus constant or a longer horizon to see UCB win; not tried.
- Failed: nothing rerun; first configuration as above.
