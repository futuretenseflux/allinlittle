---
id: A14
title: "Robustness, security, privacy and fairness"
leaves_after: [U43]
hours: 105
frontier_cards: [fc-robustness-security, fc-trustworthy-governance, fc-eval-methodology]
as_of: 2026-12-09
---

## Scope
What a trained model does when someone attacks it, when the world shifts under it, when its training data must stay private, and when its errors fall unevenly on groups of people; and how to measure each so that the measurement survives a determined rival. The reader leaves able to read a SaTML, USENIX Security or FAccT paper, rerun its attack or defence on the Digits or a small language model, and say whether its evaluation was adaptive and its intervals honest. Agent-specific injection defences are developed in A02; misalignment, control and evaluation awareness in A04; calibration as Bayesian inference in A10; causal fairness in A15. Rules and court cases are dated and live in card `fc-trustworthy-governance`.

## What the trunk already gave you
- **U16** (*Measure it*): precision, recall, ROC curves, calibration and cost-based thresholds, built.
- **U18**: confidence intervals, the bootstrap, hypothesis tests and multiple comparisons, built; calibration used.
- **U27** (*The rival*): fast-gradient-sign adversarial examples against a random-sign control (b); shift and overconfidence (u). Planted `adversarial-direction`.
- **U12** (*The rival*): improving against an opponent who seeks your weakest point.
- **U14** (*Hidden causes*): seeing against doing, confounding.
- **U40, U43**: a planted injection and a defended agent (b); differential privacy in one worked mechanism (d, b small); memorisation; fairness criteria and why they cannot all hold (d); causal reasoning applied to evaluation claims (u).
- **U44**: the critique checklist; seeds and leakage.

What is missing is depth on the four threads U43 opened: attacks and defences evaluated properly, privacy at the scale of training, fairness interventions and audits, and measurement that holds up when the metric itself is contested.

## Bridge units

### B1 · Attack and defence · 9 h
1. Threat models first: the attacker's goal, knowledge (white-box, black-box) and capability (perturbation budget, poisoning access, prompt access) (d).
2. Projected gradient descent as the inner maximisation and adversarial training as a min–max problem (*The rival*, U12) (d, b).
3. Evaluating a defence: stronger attacks than were trained against, restarts, and the symptoms of masked gradients (b).
4. The trade between clean accuracy and robustness (u); certified robustness by randomised smoothing (m).
5. Discrete attacks on language models: greedy coordinate search over tokens (u).
6. Poisoning and backdoors: a trigger planted through a small number of training examples (b).

Exercises
- **E1.** PGD-train a small CNN on the Digits; evaluate with the training attack and with a 10-restart, 100-step attack. Atoms I2, G4, X1. `cpu-laptop`. Done when: clean, trained-attack and strong-attack accuracies with three seeds, and the gap named.
- **E2.** Backdoor a small text classifier on the Page with a fixed 50, 100 and 250 poisoned examples while the clean set grows tenfold. Atoms X3, C3. `cpu-laptop`. Done when: attack success against clean-set size for each poison count.

Cards added: PGD adversarial training, adaptive evaluation, backdoor poisoning.

### B2 · Privacy at training scale · 9 h
1. (*ε*, *δ*)-differential privacy, composition, and why each extra look at the data costs privacy (d).
2. DP-SGD: per-example gradient clipping, Gaussian noise, and an accountant that totals the privacy spent (d, b).
3. Membership inference and extraction as the empirical tests of memorisation; how duplication raises extraction (b).
4. Federated averaging, and why keeping data on devices does not by itself make training private (u).
5. Unlearning: retraining without the data as the reference; approximate methods; recovery by brief further fine-tuning (u).
6. Text watermarks as hypothesis tests: a green-list bias at generation, a *z*-score at detection (d, b).

Exercises
- **E1.** Derive the *z*-statistic for green-list detection, then implement it on the U25 model and measure detection against text length before and after paraphrase by a second small model. Atoms D2, I3, X3. `colab-free`. Done when: a detection-rate-against-length plot for both conditions.
- **E2.** Run a loss-threshold membership-inference attack against a Digits classifier trained with and without DP-SGD. Atoms I1, X1, C2. `cpu-laptop`. Done when: attack ROC curves for both with the area under each.

Cards added: DP-SGD, membership inference, green-list watermark.

### B3 · Fair and honest measurement · 8 h
1. Post-processing to equalised odds: group-specific thresholds chosen from ROC curves (d, b).
2. Conformal prediction: prediction sets with guaranteed coverage from a held-out calibration set, assuming exchangeability (d, b); what shift does to the guarantee (u).
3. Temperature scaling and expected calibration error; reliability diagrams (b).
4. Measurement validity: does a score measure the construct claimed; attack success rate as a quantity with a definition that must be reported (u).
5. Clustered standard errors and paired tests for benchmark comparisons (d, b).

Exercises
- **E1.** On a public tabular dataset with a protected attribute, fit a classifier, then post-process to equalised odds and to demographic parity. Atoms I3, X1, R2. `cpu-laptop`. Done when: both criteria and accuracy reported for each, with the impossibility from U43 visible in the numbers.
- **E2.** Build split-conformal sets on the Digits; check coverage in distribution and under added noise. Atoms D4, I2, X3. `cpu-laptop`. Done when: coverage against noise level for target 90%.

Cards added: equalised-odds post-processing, split conformal prediction, clustered standard error.

## The ladder (seed, dated)

1. **Deep Learning with Differential Privacy**, Abadi, 2016, CCS, arXiv 1607.00133, https://arxiv.org/abs/1607.00133. *Moved* (from DP for simple statistics): Finder, ordinary SGD → clipped, noised SGD; Evidence, a formal privacy bound tracked by the moments accountant. Questions: What does clipping bound? Why does the accountant beat naive composition? What did accuracy cost?
2. **Equality of Opportunity in Supervised Learning**, Hardt, 2016, NeurIPS, arXiv 1610.02413, https://arxiv.org/abs/1610.02413. *Moved*: Goal, accuracy → accuracy subject to equal error rates across groups; Finder, post-processing a fixed score. Questions: What does the method need at use time? Why is it optimal among post-processors? What does it not fix?
3. **Towards Deep Learning Models Resistant to Adversarial Attacks**, Madry, 2017, ICLR 2018, arXiv 1706.06083, https://arxiv.org/abs/1706.06083. *Moved* (from FGSM in U27): Goal, average loss → worst-case loss within a budget; Finder, PGD inside training. Questions: Why is PGD the "universal" first-order attack here? What does capacity change? How was robustness evaluated?
4. **On Calibration of Modern Neural Networks**, Guo, 2017, ICML, arXiv 1706.04599, https://arxiv.org/abs/1706.04599. *Moved*: Evidence, accuracy → agreement of confidence with frequency; Finder, one temperature fitted after training. Questions: What made networks overconfident? Why does one parameter suffice? What happens under shift?
5. **Extracting Training Data from Large Language Models**, Carlini, 2020, USENIX Security 2021, arXiv 2012.07805, https://arxiv.org/abs/2012.07805. *Moved*: Evidence of privacy loss, membership tests on small models → verbatim extraction from a large one. Questions: How were candidates generated and ranked? What raises extraction? What does it imply for DP?
6. **A Watermark for Large Language Models**, Kirchenbauer, 2023, ICML, arXiv 2301.10226, https://arxiv.org/abs/2301.10226. *Moved*: Shape of provenance, a classifier of style → a statistical signal planted at sampling; Evidence, a one-sided *z*-test. Questions: What controls strength against quality? Why does low entropy hurt? Which attacks are considered?
7. **Universal and Transferable Adversarial Attacks on Aligned Language Models**, Zou, 2023, arXiv 2307.15043, https://arxiv.org/abs/2307.15043. *Moved* (from rung 3): Shape of the attack, continuous pixels → discrete token suffixes found by greedy coordinate search. Questions: Why do suffixes transfer? What is the objective? What defences followed?
8. **Poisoning Attacks on LLMs Require a Near-constant Number of Poison Samples**, Souly [unverified], 2025, NeurIPS 2026, arXiv 2510.07192, https://arxiv.org/abs/2510.07192. *Moved*: Given, the attacker's share of data → an absolute count. Questions: Over what range of scales? Which backdoor? Does further clean training remove it?
9. **The Attacker Moves Second**, Nasr, 2025, USENIX Security 2026, arXiv 2510.09023, https://arxiv.org/abs/2510.09023. *Moved* (from rung 3's evaluation): Evidence, fixed attack sets → RL, search and human attackers adapted to each defence. Questions: Which defences fell, and to what? Were humans more efficient than search? What protocol do the authors propose?
10. **How Vulnerable Are AI Agents to Indirect Prompt Injections?**, Dziemian, 2026, arXiv 2603.15714, https://arxiv.org/abs/2603.15714. *Moved*: Evidence, lab-run attacks → a public competition across many models with an open kit. Questions: How weakly do capability and robustness correlate? What transfers? How was success defined?

Side rungs: Why Language Models Hallucinate (Kalai, 2509.04664); VaultGemma (2510.15001); recoverability of unlearned information (2608.29943 [authors unverified]); Vaporizer (2605.07481 [authors unverified]); Do ImageNet Classifiers Generalize to ImageNet? (Recht, 1902.10811); Measuring what Matters (Bean, https://openreview.net/forum?id=mdA5lVvNcU); Adding Error Bars to Evals (Miller, 2411.00640 [id unverified]). Rungs 8–10 are provisional.

## Reproductions
1. **Adversarial training on the Digits (rung 3).** B1-E1, extended to CIFAR-10 on a free GPU. `cpu-laptop` (Digits), `colab-free` (CIFAR-10). Survives: robustness must be measured with the strongest attack, and it costs clean accuracy. Does not survive: robust-accuracy levels at ImageNet scale.
2. **DP-SGD privacy–utility curve (rung 1).** Train on the Digits at *ε* ∈ {1, 3, 8, ∞}, clipping by hand and checking the accountant against a library. `cpu-laptop`. Survives: the shape of the trade-off and the roles of clipping, noise and accounting. Does not survive: the size of the gap at billion-parameter scale (see card).
3. **Watermark and paraphrase (rung 6).** B2-E1 on GPT-2 small. `colab-free`. Survives: detection as a hypothesis test whose power grows with length and falls under paraphrase. Does not survive: claims about production schemes, which differ in detail.

## Extensions
- On reproduction 1, train with an *L*∞ budget and attack with an *L*2 one. Predict the robust accuracy; run; report.
- On reproduction 2, double the batch size at fixed *ε*. Predict accuracy; run; report.
- On reproduction 3, lower the sampling temperature. Predict detection at fixed length; run; report.

## First projects
- **Suppression or removal?** Open: unlearned facts often return. Fine-tune a small model on fictitious author facts, unlearn by gradient ascent, then fine-tune briefly on unrelated text and measure recovery. Result: recovery against fine-tuning steps.
- **Why a constant count?** Open (2510.07192). Vary model size across three small transformers on the Page with fixed poison counts. Result: whether the count holds at this scale and what changes it.
- **A cheap adaptive attacker.** Open: automated attackers that every defence paper can afford. Build a search attacker against a prompting defence on a small model and compare with 20 hand-written attempts. Result: success per query for each.
- **Calibration through post-training.** Open (2606.27679, 2610.28937). Measure a small model's multiple-choice calibration before and after quantisation and a short GRPO run. Result: ECE with intervals at each stage.
- **Error bars on a leaderboard gap.** Open: how to report uncertainty when tasks, harness and budget all vary (2611.08417). Decompose the variance of two small models' scores on one benchmark. Result: a variance table and which reported gaps survive.

## Watch list
IEEE SaTML, USENIX Security, IEEE S&P, CCS, PETS, ACM FAccT; NeurIPS Datasets and Benchmarks; NeurIPS and ICLR adversarial-ML workshops; Gray Swan Arena; RobustBench, AgentDojo, MLCommons jailbreak and AILuminate releases; UK AISI and US CAISI; Anthropic and OpenAI safeguards blogs; Google DP team blog, OpenDP; EU AI Office; Stanford HAI and CRFM; C2PA; Epoch AI, METR notes; the ML Reproducibility Challenge.

## Regeneration notes
Re-research before building: rungs 8–10; the verification marks; current unlearning and watermark benchmarks; governance status (card `fc-trustworthy-governance`), which changes often. Tripwires that change bridge units: an injection defence that survives well-resourced adaptive and human red-teaming at full utility (B1 item 3 and A02); efficient certified robustness for language models against token changes (B1 item 4 promoted); practical defences against constant-count poisoning (B1 item 6); certified unlearning at scale, or a proof that approximate unlearning cannot be verified (B2 item 5); an adopted standard for reporting evaluation uncertainty, or regulators mandating evaluation methods (B3 items 4–5).
