---
id: A08
title: Robotics and embodied AI
leaves_after: [U36, U41]
hours: 115
frontier_cards: [fc-robotics, fc-offline-imitation, fc-video-world-models]
as_of: 2026-12-09
---

## Scope
Learning to control physical bodies: manipulation and locomotion policies learned from demonstrations, vision–language–action models (VLAs), reinforcement learning in simulation and its transfer to reality, RL on top of imitation, and learned world models used to plan with or to evaluate policies. Every reproduction here runs in a simulator the reader writes or in a free simulator on a free cloud GPU; no robot is needed. Its edges: general RL algorithms belong to A05; video generation to A06; visual encoders to A07.

## What the trunk already gave you
- **U36**: behaviour cloning, compounding error derived, DAgger built, offline learning at use, Decision Transformer small. The core of robot imitation, already in hand.
- **U33–U34** (K-LOOP): Q-learning, policy gradients, actor–critic, PPO at use, continuous actions at use, rewards satisfied in unintended ways.
- **U35** (K-CACHE, K-SEARCH): learning a model and planning in it; the spectrum from reaction to deliberation.
- **U30**: flow matching and guidance built, which return as action heads. **U26**: pretrained encoders, low-rank adapters. **U41**: actions as tokens at use; VLAs and the simulation-to-reality gap met.
- **U14** (K-HIDDEN): localising in the Maze from noisy sensors. **U03**/**U06** (K-DESCENT): descent, which solves inverse kinematics. **U18**: intervals and the bootstrap, for success rates.

## Bridge units

### B1 · Bodies, frames and a simulator of your own · 9 h
1. Poses: rotations and translations as matrices; composing frames (d; U05 recognised).
2. Forward kinematics of a planar two-link arm; inverse kinematics by descent with the Jacobian (d, b).
3. Feedback control: a proportional–derivative controller, its gains, stability seen in simulation (d, b).
4. Writing a simulator: state, forces, semi-implicit Euler steps, contact as a stiff spring with friction, and why step size matters (b, as `bench/sim`).
5. What an action is: joint torques, joint targets or end-effector deltas; control rate and latency (u).

Exercises:
- Build `bench/sim`: a planar two-link arm and a block on a table that it can push. Atoms I1, I2, D1. `cpu-laptop`. Done when inverse kinematics reaches 100 random targets within a stated tolerance and energy is conserved without friction to within a stated drift.
- Sweep PD gains and simulator step size; find overshoot, settling time and the step at which contact blows up. Atoms X3, G3, D5. `cpu-laptop`. Done when the plots name the largest stable step.

Cards added: PD control; inverse kinematics by descent.

### B2 · Imitation at robot scale · 9 h
1. Multimodal demonstrations: averaging two good routes round an obstacle gives a bad one; squared error is Gaussian surprise (d; U08 recognised).
2. Action chunking: predict several future actions at once, execute some, blend overlapping chunks (b).
3. Flow-matching and diffusion action heads conditioned on observations (b; U30 recognised).
4. Assembling a VLA: a pretrained vision–language backbone, an action expert, discrete action tokens against continuous heads (u).
5. Evaluating policies: success rate with intervals, held-out initial conditions, perturbation suites (b).

Exercises:
- In `bench/sim`, push the block round an obstacle from demonstrations that pass both left and right; compare squared-error cloning with a flow head, each with and without chunking, over 100 trials. Atoms I5, X1, X4. `cpu-laptop`. Done when success rates carry intervals and failures of the regression policy are shown.
- Write a perturbation suite (start pose, friction, block mass, sensor noise) and score the best policy on it. Atoms C2, G4, X3. `cpu-laptop`. Done when the drop under each perturbation is reported with an interval.

Cards added: action chunking; diffusion or flow policy; VLA.

### B3 · Simulation to reality, and RL on top of imitation · 9 h
1. The reality gap: unmodelled dynamics, latency, sensor noise (u).
2. Domain randomisation: train across a family of simulators so that reality is one more member (b; K-BET recognised).
3. Massively parallel simulation on a GPU and why it suits on-policy RL (u).
4. Improving a cloned policy with reward: residual policies, advantage-conditioned policies, staying near the demonstrations (d, b).
5. Learned world models as simulators and evaluators; ranking policies in a model against reality (u).

Exercises:
- Treat a held-out variant of `bench/sim` (different friction, mass and latency) as "reality"; train PPO with and without randomisation and measure the transfer gap. Atoms X1, X4, C2. `colab-free`. Done when the gap is reported for both with intervals.
- MuJoCo Playground Colab quickstart (https://github.com/google-deepmind/mujoco_playground; arXiv 2502.08844): train a locomotion policy with randomisation on and off. Atoms S2, I6, X1. `colab-free`. Done when both policies are scored on a perturbed environment neither trained on.

Cards added: domain randomisation; residual RL; advantage-conditioned policy.

## The ladder (seed, dated)
1. **Diffusion Policy** — Chi et al., 2023, RSS, arXiv 2303.04137, https://arxiv.org/abs/2303.04137 (read with ACT, arXiv 2304.13705). Moved (from U36 cloning): Shape, one action → a distribution over action sequences sampled by denoising. Ask: Why chunks? What does the denoiser fix that regression cannot? What does it cost at use?
2. **RT-2** — Brohan et al., 2023, CoRL, arXiv 2307.15818, https://arxiv.org/abs/2307.15818. Moved (from task-specific cloning): Shape, actions written as tokens of a pretrained vision–language model; Given, web data co-trained with robot data. Ask: How are actions tokenised? What transfers from the web? Which generalisation test is most convincing?
3. **Open X-Embodiment** — Open X-Embodiment Collaboration (O'Neill et al.), 2023, ICRA 2024, arXiv 2310.08864, https://arxiv.org/abs/2310.08864. Moved: Given, one robot's data → data pooled from many robots and labs. Ask: How are action spaces reconciled? When does pooling hurt? What did diversity buy over volume?
4. **OpenVLA** — Kim et al., 2024, CoRL, arXiv 2406.09246, https://arxiv.org/abs/2406.09246. Moved (from rung 2): Evidence, open weights and code so claims can be checked; Finder, adapter fine-tuning for new robots. Ask: What does openness allow? How cheap is adaptation? Where does it trail closed models?
5. **π0** — Black et al., 2024, arXiv 2410.24164, https://arxiv.org/abs/2410.24164. Moved (from rung 4): Shape, action tokens → a flow-matching action expert emitting continuous chunks. Ask: Why flow over tokens? How do expert and backbone share attention? What is the control rate?
6. **GR00T N1** — NVIDIA (Bjorck et al.), 2025, arXiv 2503.14734, https://www.alphaxiv.org/abs/2503.14734. Moved (from rung 5): Shape, a slow reasoning model and a fast action module; Given, real, human-video and synthetic data. Ask: Why two speeds? How is human video turned into training signal? What does synthetic data add?
7. **SmolVLA** — Shukor et al., 2025, arXiv 2506.01844, https://arxiv.org/abs/2506.01844. Moved (from rung 5): Shape, shrunk to consumer hardware; Given, community LeRobot data. Ask: What was cut and what was kept? How noisy is community data? What survives at small scale?
8. **V-JEPA 2** — Assran et al., 2025, arXiv 2506.09985, https://arxiv.org/abs/2506.09985. Moved (from reactive policies): Finder at use, search over actions in a learned embedding model (K-SEARCH); Given, internet video plus a little robot data. Ask: Why predict embeddings, not pixels? What does the planner optimise? What limits horizon?
9. **π\*0.6: a VLA That Learns From Experience** — Physical Intelligence, 2025, arXiv 2511.14759; RSS 2026, https://arxiv.org/abs/2511.14759. Moved (from rung 5): Given adds the robot's own attempts and human corrections; Goal adds reward through advantage conditioning. Ask: Why condition on advantage rather than follow a policy gradient? Where does the value come from? What do corrections contribute?
10. **Gemini Robotics 2** (technical blog) — Google DeepMind, 30 July 2026, https://deepmind.google/blog/gemini-robotics-2-brings-whole-body-intelligence-to-robots/. Moved (from rung 6): Shape, a reasoning model orchestrating a VLA over minutes-long tasks on a whole humanoid. Evidence: the lab's own task suite, not a paper. Ask: What would an independent evaluation need? Which skills lag, and why? What does the hierarchy buy?

## Reproductions
1. **Multimodal actions and chunks** (rung 1). First in `bench/sim` (state-based, `cpu-laptop`), then Diffusion Policy against ACT and plain cloning on PushT in the gym-pusht simulator through Hugging Face LeRobot with reduced training steps (`colab-free`). Survives: expressive action distributions and chunking beat regression on multimodal demonstrations. Lost: robustness on real images and hardware.
2. **A small VLA and a brittle benchmark** (rung 7). SmolVLA (https://huggingface.co/lerobot/smolvla_base) fine-tuned briefly on a LIBERO subset in simulation, then evaluated with object positions and camera moved, after LIBERO-PRO (https://arxiv.org/pdf/2510.03827). `colab-free`; if fine-tuning exceeds an hour, the builder evaluates a published fine-tuned checkpoint instead. Survives: how a VLA is assembled, and that benchmark success can be memorisation. Lost: behaviour at full scale and on hardware.
3. **Learning from one's own attempts** (rung 9). In `bench/sim`, clone a policy from mixed-quality demonstrations, run it, fit a value from its outcomes, retrain conditioned on advantage, and repeat twice. `cpu-laptop`. Survives: advantage conditioning improves a cloned policy from its own mixed experience without a policy gradient. Lost: human corrections, real noise, VLA scale.

## Extensions
1. In reproduction 1, sweep chunk length from 1 to 32. Predict the shape of the success curve, run, report.
2. In reproduction 2, move the camera and the objects separately. Predict which hurts more, run, report.
3. In reproduction 3, replace advantage conditioning with a small residual RL head on the frozen cloned policy. Predict which improves faster per rollout, run, report.

## First projects
1. **A benchmark that resists memorisation.** Open: LIBERO is saturated and collapses under perturbation. In `bench/sim`, test whether a perturbation suite ranks five policies the same way as a held-out "reality" variant. Result: a rank correlation with an interval.
2. **Ranking policies inside a world model.** Open. Train a small action-conditioned model on `bench/sim` data (or start from the Nano World Models Colab, arXiv 2605.23993) and rank policies in it. Result: rank agreement with the simulator, against model size.
3. **Human demonstrations from a different body.** Open: how much human video can replace teleoperation. In `bench/sim`, demonstrate with a point "hand" instead of the arm and learn through an end-effector action space. Result: robot demonstrations saved per hand demonstration.
4. **The least RL signal that helps.** Open (arXiv 2607.27203). Improve a cloned policy with success labels only, a learned advantage, or a full value function. Result: improvement per rollout for each.
5. **How wide should randomisation be?** Open in practice. Sweep the randomisation range in `bench/sim` and MuJoCo Playground. Result: the transfer-gap curve and where too wide starts to cost.

## Watch list
CoRL, RSS, ICRA and IROS; NeurIPS and ICLR robot-learning tracks. Physical Intelligence (https://pi.website), Google DeepMind robotics, NVIDIA GEAR, Hugging Face LeRobot; Sergey Levine and Seohong Park on arXiv; OGBench. RoboArena for distributed real-world evaluation (https://arxiv.org/html/2506.18123v2). Survey: VLAs, November 2026, https://arxiv.org/pdf/2611.18372. Humanoid company updates are mostly not peer-reviewed.

## Regeneration notes
Re-research rungs 6–10 and the scaling debate: real-robot data, human video, or simulation and world models. Rung 10 is a blog; replace it with a paper if one appears. Candidate rungs: the CoRL 2026 best paper SuperMimic (Liao et al.) [arXiv id not confirmed]; RL fine-tuning of flow VLAs in simulation (πRL, arXiv 2510.25889); Dreamer 4 (arXiv 2509.24527). Tripwires: a VLA trained mostly on human video or world-model data matching teleoperation-trained ones adds a bridge item on cross-embodiment action representations; an accepted real-world benchmark with clear scaling laws changes B2 item 5; a learned world model replacing physics simulators for sim-to-real changes B3 items 2 and 5; reliable multi-hour humanoid household work shifts the Ascent toward deployment and safety.
