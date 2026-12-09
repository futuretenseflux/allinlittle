---
id: fc-robustness-security
title: Robustness and security
as_of: '2026-12-09'
review_by: '2027-03-09'
volatility: fast
feeds_units:
- U43
feeds_ascents:
- A14
source: evidence/research/frontier_interp_safety_eval.md
---

# Robustness and security

As of 9 December 2026. Review by 9 March 2027. Statements about 2025 or later carry a URL; anything marked [unverified] may not be used to fill a slot.

## State of play
The focus has moved from L_p image perturbations to LLM and agent security.
- **Jailbreaks.** Handled with layered defences: safety training, classifiers, monitoring.
- **Prompt injection.** The leading agent threat. The most defensible approach is system-level isolation of control flow from data (CaMeL and successors).
- **Adaptive attacks.** Twelve published defences were broken in Oct 2025, mostly at >90% ASR. Credible evaluations now need adaptive and human red-teaming.
- **Frontier robustness.** A 2026 competition found every frontier model vulnerable to indirect injection (ASR 0.5–8.5%).
- **Poisoning.** It needs about 250 documents regardless of model size.
- **Classic robustness.** PGD adversarial training with AutoAttack evaluation is still standard.
- **Uncertainty.** LLM work centres on hallucination detection, and binary-graded benchmarks are argued to reward guessing.

The field disagrees on whether model-level robustness can ever suffice or whether only architectural isolation can. URLs for every claim are in the "Moving" bullets below.

## Durable vs moving
**Durable:**
- Evaluate against adaptive attackers (Kerckhoffs' principle, Athalye et al. 2018 on obfuscated gradients).
- Adversarial training as robust optimisation (Madry et al.), and the trade-off between robustness and accuracy.
- Threat-model-first thinking: attacker goals, knowledge and capabilities.
- Under distribution shift, average-case accuracy overstates reliability (WILDS lineage).
- Proper scoring rules, calibration (ECE, reliability diagrams), temperature scaling, and conformal prediction as distribution-free coverage.

**Moving (last 18 months):**
- **Adaptive attacks broke LLM defences.** RL, search and human attacks broke 12 defences at mostly >90% ASR (Nasr et al., Oct 2025, USENIX Security 2026, https://arxiv.org/abs/2510.09023).
- **Indirect prompt injection measured at scale.**
  - A 2026 public competition collected 272k attempts against 13 models, with ASR from 0.5% (Claude Opus 4.5) to 8.5% (Gemini 2.5 Pro). Capability and robustness correlated only weakly (https://arxiv.org/abs/2603.15714).
  - Agent-swarm adaptive injection appeared in 2026 (GDM, https://arxiv.org/abs/2611.11861).
- **Design-level injection defences.** CaMeL-style defences now extend to multi-agent systems (https://arxiv.org/abs/2610.05640). Adversarial training aimed specifically at injection has appeared (SecPO, https://arxiv.org/abs/2610.41998).
- **Constant-count poisoning.** Poisoning takes a roughly constant number of samples (about 250 documents) across model scales (https://arxiv.org/abs/2510.07192; https://www.anthropic.com/research/small-samples-poison; NeurIPS 2026 poster https://neurips.cc/virtual/2026/poster/154663).
- **Standardised jailbreak benchmarking.** MLCommons released Jailbreak Benchmark v1.0 (Oct 2026, https://arxiv.org/abs/2610.02827).
- **Better reporting.** A 2026 audit argues that defence papers under-report how ASR was measured (https://arxiv.org/abs/2612.00254).
- **Hallucination as an incentive problem.** Hallucination is reframed as a statistical and incentive problem: evaluations penalise abstention (https://arxiv.org/abs/2509.04664).
- **Probe-based uncertainty estimation.** It grew quickly, but transfer across settings is a known weakness (https://arxiv.org/abs/2606.27679).

## Paper ladder
1. **Towards Deep Learning Models Resistant to Adversarial Attacks**, Madry et al., 2017 (ICLR 2018), arXiv:1706.06083. https://arxiv.org/abs/1706.06083. It established PGD and adversarial training as robust optimisation.
2. **On Calibration of Modern Neural Networks**, Guo et al., 2017 (ICML), arXiv:1706.04599. https://arxiv.org/abs/1706.04599. It showed that modern networks are miscalibrated and introduced temperature scaling.
3. **Not What You've Signed Up For: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection**, Greshake et al., 2023, arXiv:2302.12173. https://arxiv.org/abs/2302.12173. It defined indirect prompt injection.
4. **Universal and Transferable Adversarial Attacks on Aligned Language Models (GCG)**, Zou et al., 2023, arXiv:2307.15043. https://arxiv.org/abs/2307.15043. It was the first general optimisation-based jailbreak.
5. **Defeating Prompt Injections by Design (CaMeL)**, Debenedetti et al., 2025, arXiv:2503.18813 [ID unverified; the paper is confirmed as the CaMeL reference in https://arxiv.org/abs/2610.05640]. It introduced system-level, capability-based isolation.
6. **Why Language Models Hallucinate**, Kalai et al., 2025, arXiv:2509.04664. https://arxiv.org/abs/2509.04664. It links calibration, abstention and benchmark incentives.
7. **Poisoning Attacks on LLMs Require a Near-constant Number of Poison Samples**, Anthropic / UK AISI / Turing (first author Souly [unverified]), 2025, arXiv:2510.07192, NeurIPS 2026. https://arxiv.org/abs/2510.07192. It overturned the assumption that poisoning scales with data share.
8. **The Attacker Moves Second: Stronger Adaptive Attacks Bypass Defenses Against LLM Jailbreaks and Prompt Injections**, Nasr, Carlini, Sitawarin, Schulhoff, … Tramèr, 2025, USENIX Security 2026, arXiv:2510.09023. https://arxiv.org/abs/2510.09023. It is the current methodological bar for defence evaluation.
9. **How Vulnerable Are AI Agents to Indirect Prompt Injections? Insights from a Large-Scale Public Competition**, Dziemian et al., 2026, arXiv:2603.15714. https://arxiv.org/abs/2603.15714. It is the best current cross-lab measurement of agent injection robustness, and it ships an open evaluation kit.

## Open problems
- Can an injection defence give a formal guarantee, such as noninterference relaxed for useful agents, without destroying utility? (https://arxiv.org/abs/2611.11506, https://arxiv.org/abs/2611.17115)
- Why does a fixed number of poison documents suffice regardless of model size? What detection or data-filtering method scales against it?
- How can you build an automated adaptive attacker cheap enough that every defence paper can run it? Can you show that it matches human red-teamers? (https://arxiv.org/abs/2510.09023 found humans still more query-efficient.)
- Do uncertainty probes transfer across tasks, domains and model updates? Can calibration be preserved through RL post-training and quantisation? (https://arxiv.org/abs/2606.27679, https://arxiv.org/abs/2610.28937)
- Is robustness to injection a property of training recipes rather than capability, as the weak GPQA–ASR correlation suggests? What in the recipe matters? (https://arxiv.org/abs/2603.15714)

## Laptop-scale reproductions
1. **FGSM/PGD and adversarial training on MNIST or CIFAR-10** (CPU for MNIST, free Colab for CIFAR, about 30–60 min). Attack a small CNN, adversarially train it, then evaluate with a stronger PGD (more steps, restarts) than you trained against. Lesson: robustness must be measured with the strongest attack, and adversarial training costs clean accuracy.
2. **Temperature scaling and reliability diagrams** (CPU, 15 min, pretrained CIFAR-10 ResNet or a small LLM's multiple-choice logits). Compute ECE before and after fitting one temperature on held-out data, then shift the data (CIFAR-10-C corruptions) and see calibration degrade. Lesson: calibration is cheap to fix in-distribution and fragile under shift.
3. **Static versus adaptive prompt injection in AgentDojo** (free API tier or a small open model). Run the static injection suite with and without a prompting defence (spotlighting or sandwiching), then hand-iterate 20–50 adaptive injections against the defended agent. Lesson: defences that look strong on static benchmarks fail under adaptation, as in https://arxiv.org/abs/2510.09023.
   - *Alternative:* backdoor a small text classifier with a fixed 50–250 poisoned examples while scaling clean data 10×. This illustrates the constant-count finding from https://arxiv.org/abs/2510.07192.

## Benchmarks and numbers
- **Indirect Prompt Injection Arena (Gray Swan, UK AISI, US CAISI, labs).** ASR ran from 0.5% (Claude Opus 4.5) to 8.5% (Gemini 2.5 Pro). On transfer of the curated attacks, Gemini 3 Pro scored 16% and Claude Opus 4.5 2.5% (Mar 2026, https://arxiv.org/abs/2603.15714).
- **Adaptive attacks on defences.**
  - Twelve defences were broken, mostly at >90% ASR.
  - MetaSecAlign went from 2% ASR on static AgentDojo attacks to 96% under adaptive search.
  - Circuit Breakers fell to an RL attack at 100% ASR on HarmBench.
  - (Oct 2025, https://arxiv.org/abs/2510.09023)
- **Poisoning.** About 250 poisoned documents backdoor models across the scales tested (Oct 2025, https://www.anthropic.com/research/small-samples-poison).
- **Standard suites.** HarmBench (jailbreak), AgentDojo (injection), MLCommons Jailbreak Benchmark v1.0 (https://arxiv.org/abs/2610.02827), RobustBench (L_p robustness, live leaderboard at robustbench.github.io; specific current SOTA numbers not checked here).

## Watch list
- IEEE SaTML, USENIX Security, IEEE S&P, CCS
- NeurIPS and ICLR adversarial ML workshops
- Gray Swan Arena challenges (quarterly IPI updates promised in https://arxiv.org/abs/2603.15714)
- Simon Willison's prompt-injection tag
- UK AISI and US CAISI publications
- Anthropic and OpenAI safeguards blogs
- RobustBench, AgentDojo leaderboard, MLCommons AILuminate and jailbreak releases

## Tripwires
- A prompt-injection defence that survives a well-resourced adaptive and human red-team at full agent utility. This would turn the chapter from "unsolved" to "engineering".
- An efficient, provable certificate of robustness for LLM outputs against discrete token perturbations at realistic scale.
- Practical defences against constant-count poisoning in web-scale pretraining, or a large real-world poisoning incident in a frontier model.

## Refresh queries
Run each with the current year, then visit the watch list above and this year's accepted-paper lists for the venues named there.
- "jailbreak defense adaptive attack {year}"
- "prompt injection {year}"
- "data poisoning LLM {year}"
- "adversarial robustness benchmark {year}"
- "calibration uncertainty LLM {year}"
