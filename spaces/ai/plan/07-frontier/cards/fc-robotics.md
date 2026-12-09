---
id: fc-robotics
title: Robotics and embodied AI
as_of: '2026-12-09'
review_by: '2027-03-09'
volatility: fast
feeds_units:
- U41
feeds_ascents:
- A08
source: evidence/research/frontier_generative_multimodal_embodied.md
---

# Robotics and embodied AI

As of 9 December 2026. Review by 9 March 2027. Statements about 2025 or later carry a URL; anything marked [unverified] may not be used to fill a slot.

## State of play
The dominant manipulation recipe is the vision-language-action model (VLA): a pretrained VLM backbone plus an action head, usually flow matching producing action chunks, trained on pooled multi-robot teleoperation data and, increasingly, egocentric human video and simulation; most models are 3–7B parameters, with a sub-1B tier for consumer GPUs (survey, Nov 2026, https://arxiv.org/pdf/2611.18372). Architectures split three ways: monolithic (π0, OpenVLA), dual-system slow-VLM/fast-policy (GR00T), and hierarchical planner + VLA (Gemini Robotics 2 with ER 2, July 2026, https://deepmind.google/blog/gemini-robotics-2-brings-whole-body-intelligence-to-robots/). The big 2025–26 shift is reinforcement learning on top of imitation: π*0.6/RECAP halves failure rates on hard real tasks (https://arxiv.org/abs/2511.14759), and small RL heads on a frozen VLA speed up precise stages up to 3x (https://pi.website/research/rlt). Humanoid whole-body control comes from sim-to-real RL and motion imitation; CoRL 2026's best paper scaled it with a differentiable world model (SuperMimic, https://tech.ifeng.com/c/8xzSPY04jwK). The field disagrees on whether large real-robot data, human video, or world-model/simulation data is the scaling path.

## Durable vs moving
Durable:
- Behaviour cloning with action chunking and expressive (diffusion/flow) action distributions.
- Sim-to-real RL with domain randomisation for locomotion; massively parallel GPU simulation.
- Co-training on web vision-language data plus robot data to transfer semantics (RT-2 lineage).
- Cross-embodiment data pooling (Open X-Embodiment) and the importance of data diversity over volume.
- Real-world evaluation as the final arbiter; simulation scores alone mislead.

Moving:
- From pure imitation to RL post-training of VLAs (π*0.6, Nov 2025; RL token, Mar 2026; SimpleVLA-RL, https://www.alphaxiv.org/abs/2509.09674).
- Hierarchical "embodied reasoning" VLMs orchestrating VLAs over minutes-long tasks (Gemini Robotics 2 / ER 2, Jul 2026).
- Humanoid VLAs and whole-body loco-manipulation (GR00T N1, https://www.alphaxiv.org/abs/2503.14734; Ψ0, https://www.alphaxiv.org/abs/2603.12263).
- World models as data engines and evaluators for policies (section 2; Genie 4 / Runway demos, https://www.deeplearning.ai/the-batch/world-models-become-robot-playgrounds/).
- Benchmarks: LIBERO saturated (97–99%) while perturbation suites show collapse (LIBERO-PRO, https://arxiv.org/pdf/2510.03827); move to distributed real-world evaluation (RoboArena, https://arxiv.org/html/2506.18123v2).
- Big-lab general VLAs (Qwen-VLA unifying manipulation and navigation, https://www.alphaxiv.org/abs/2605.30280).

## Paper ladder
1. Diffusion Policy: Visuomotor Policy Learning via Action Diffusion — Chi et al., 2023, RSS 2023, arXiv 2303.04137, https://arxiv.org/abs/2303.04137 — expressive multimodal action distributions; still a core baseline (read with ACT, Zhao et al., arXiv 2304.13705).
2. RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control — Brohan et al., 2023, CoRL 2023, arXiv 2307.15818, https://arxiv.org/abs/2307.15818 — coined the VLA: actions as tokens of a VLM.
3. Open X-Embodiment: Robotic Learning Datasets and RT-X Models — Open X-Embodiment Collaboration (O'Neill et al.), 2023, ICRA 2024, arXiv 2310.08864, https://arxiv.org/abs/2310.08864 — pooled cross-embodiment data.
4. OpenVLA: An Open-Source Vision-Language-Action Model — Kim et al., 2024, CoRL 2024, arXiv 2406.09246, https://arxiv.org/abs/2406.09246 — the open reference VLA.
5. π0: A Vision-Language-Action Flow Model for General Robot Control — Black et al., 2024, arXiv 2410.24164, https://arxiv.org/abs/2410.24164 — flow-matching action expert on a VLM; set the current template.
6. GR00T N1: An Open Foundation Model for Generalist Humanoid Robots — NVIDIA (Bjorck et al.), 2025, arXiv 2503.14734, https://www.alphaxiv.org/abs/2503.14734 — dual-system humanoid VLA trained on real, human-video and synthetic data.
7. SmolVLA: A Vision-Language-Action Model for Affordable and Efficient Robotics — Shukor et al., 2025, arXiv 2506.01844, https://arxiv.org/abs/2506.01844 — small VLA trained on community LeRobot data; runs on consumer hardware.
8. π*0.6: a VLA That Learns From Experience — Physical Intelligence, 2025, arXiv 2511.14759 (RSS 2026 per https://www.roboticsproceedings.org/rss22/p087.html), https://arxiv.org/abs/2511.14759 — RECAP: advantage-conditioned offline+online RL with corrections; >2x throughput on hard tasks.
9. Gemini Robotics 2 (primary technical write-up) — Google DeepMind, July 30 2026, https://deepmind.google/blog/gemini-robotics-2-brings-whole-body-intelligence-to-robots/ — hierarchical ER-VLM + VLA controlling a full humanoid; reports per-skill success rates (e.g. pick-from-floor 45.7%).
Sim-to-real/humanoid capstone: SuperMimic: Scaling Humanoid Whole-Body Control with One Differentiable World Model — Liao et al. (UC Berkeley), CoRL 2026 Best Paper, https://tech.ifeng.com/c/8xzSPY04jwK [arXiv id not confirmed].

## Open problems
- What is a robot benchmark that resists memorisation and predicts real-world performance (see LIBERO-PRO's collapse to 0% under perturbations)?
- How much can egocentric human video substitute for robot teleoperation data, and what action representation bridges them (https://www.alphaxiv.org/abs/2507.12440)?
- What is the most sample-efficient way to do RL on a large VLA in the real world (advantage conditioning, residual heads, world-model RL)?
- Can a policy evaluated inside a learned world model be ranked the same way as in reality?
- Why does multi-finger dexterity lag (e.g. 32–44% success on several Gemini Robotics 2 dexterous tasks), and is it data, hardware or the model?

## Laptop-scale reproductions
- Diffusion Policy or ACT on the PushT simulation task using Hugging Face LeRobot on a free Colab GPU (state- or image-based, reduced training steps), evaluated in sim. Lesson: why multimodal action distributions and action chunking beat plain regression in behaviour cloning.
- SmolVLA (https://huggingface.co/lerobot/smolvla_base) inference and a short fine-tune on a small LeRobot dataset or LIBERO subset; then perturb object positions/camera to mimic LIBERO-PRO. Lesson: how a VLA is assembled (VLM + flow-matching action expert) and how brittle benchmark success can be.
- Massively parallel RL with MuJoCo Playground's Colab quickstart (https://github.com/google-deepmind/mujoco_playground; paper arXiv 2502.08844, https://arxiv.org/abs/2502.08844): train a locomotion or SO-101 pick-cube policy with domain randomisation on/off. Lesson: sim-to-real RL depends on GPU-parallel simulation and randomisation.

## Benchmarks and numbers
- LIBERO: saturated; reported 97.1% (OpenVLA-OFT), 97.9% (Qwen-VLA), 98.6% (SimVLA) — survey Nov 2026, https://arxiv.org/pdf/2611.18372
- LIBERO-PRO (Oct 2025): >90%-LIBERO models drop to 0% under generalised perturbations; π0.5 retains 0.38 on one goal suite with position changes — https://arxiv.org/pdf/2510.03827. LIBERO-Plus: camera/start-pose changes drop ~95% to <30% (via the survey above).
- SimplerEnv (sim-real correlated evaluation of Google robot/WidowX policies) and CALVIN remain in use; RoboArena for distributed real-world pairwise evaluation — https://arxiv.org/html/2506.18123v2
- Gemini Robotics 2 (Jul 2026): Franka Duo precise insertion 89.6%, kitting 78.9%; Apollo humanoid pick-from-floor 45.7%; dexterous bulb screwing 36% — https://deepmind.google/blog/gemini-robotics-2-brings-whole-body-intelligence-to-robots/
- Physical Intelligence RL token (Mar 2026): ethernet insertion median 66 timesteps vs 146 teleop vs 228 base VLA — https://pi.website/research/rlt

## Watch list
- CoRL 2026 (687 accepted papers; awards above), RSS 2026, ICRA/IROS, plus NeurIPS/ICLR robot-learning tracks.
- Physical Intelligence blog (https://pi.website), Google DeepMind robotics, NVIDIA GEAR (GR00T), Hugging Face LeRobot, Qwen, Figure/1X/Agility/Tesla humanoid updates (mostly non-peer-reviewed).
- VLA surveys (e.g. https://arxiv.org/pdf/2611.18372); RoboArena leaderboard.

## Tripwires
- A VLA trained mostly on human video and/or world-model data matches one trained on large real-robot teleoperation corpora.
- An open, reproducible real-world benchmark becomes accepted and shows clear scaling laws for robot policies.
- Humanoids perform multi-hour, general household tasks with high reliability in unseen homes, shifting the field's focus from capability to deployment and safety.

## Refresh queries
Run each with the current year, then visit the watch list above and this year's accepted-paper lists for the venues named there.
- "vision-language-action model {year}"
- "robot foundation model {year}"
- "real-world robot reinforcement learning {year}"
- "humanoid robot learning {year}"
