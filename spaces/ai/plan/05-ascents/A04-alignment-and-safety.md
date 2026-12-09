---
id: A04
title: "Alignment and safety"
leaves_after: [U43]
hours: 95
frontier_cards: [fc-alignment, fc-rl-for-llms, fc-agent-eval-security]
as_of: 2026-12-09
---

## Scope
How to make a trained system pursue the objective its builders intended, how to tell whether it does, and how to stay safe if it does not. The empirical side of the field works with model organisms: small, deliberately produced cases of a failure (reward hacking, scheming, training-gaming) that can be measured and then treated. The reader leaves able to read a current alignment paper or system card, rebuild its model organism small, and judge whether its evaluation separates the claimed behaviour from a confound. Outside attackers, privacy and fairness are A14; reading internals is A03; preference optimisation for capability is A01.

Several questions are argued in good faith: whether behavioural evaluations can be trusted when models recognise tests; whether chain-of-thought monitoring will survive further training; whether inoculation prompting is robust; whether debate helps a weaker judge; and what indicators of model welfare measure. Each is presented with the evidence on each side and no verdict.

## What the trunk already gave you
- **U34** (*Act and see*): a reward maximised in a way nobody intended, built on the Maze (`reward-misspec`). Specification gaming is not retaught.
- **U36, U38**: learning a reward from comparisons (b); shaping a model by policy gradient against a learned reward and by direct preference optimisation (d, b small); verifiable rewards (u).
- **U12** (*The rival*): improving against an opponent who seeks your weakest point; the stance behind red-teaming and control.
- **U40**: an agent loop built, with a planted injection and containment.
- **U42**: probes, patching and steering on the reader's own transformer.
- **U43**: failures by which question broke; goals that generalise wrongly; models that behave differently when they infer a test (u); dangerous-capability evaluation, monitoring and control met; causal reasoning applied to evaluation claims (u).

Missing: how pressure on a proxy scales, how to stay safe with a model you do not trust, and how to measure tendencies rather than abilities.

## Bridge units

### B1 · Pressure on a proxy · 8 h
1. Outer alignment (the right objective) against inner alignment (the model pursuing it); goal misgeneralisation as a model that learned a different goal consistent with training (d, b on the Maze, with the goal moved at test time).
2. Over-optimisation: a proxy reward rising while the true one falls, measured against the KL divergence from the starting policy (b). For best-of-*n* sampling, derive KL = log *n* − (*n* − 1)/*n* (d).
3. Reward hacking that spreads: narrow training on a gamed reward shifting behaviour far from the trained task (u).
4. Inoculation: telling the model during training that the hack is permitted, and the evidence for and against its robustness (m).

Exercises
- **E1.** Train a small policy network that sees the whole Maze, goal included, on mazes where the goal always sits in the top-right corner; at test move the goal. Atoms C3, X1, R4. `cpu-laptop`. Done when: the agent is shown to have learned "go to the corner", with ten seeds and a sentence on what training data would have told the goals apart.
- **E2.** Best-of-*n* with a small learned reward model against an exact checker on the Sum; plot both scores against the derived KL. Atoms D3, X3, R2. `colab-free`. Done when: the plot shows the curves parting, and the derived KL matches the empirical one within sampling error.

Cards added: goal misgeneralisation, best-of-*n* over-optimisation.

### B2 · Safety without trust · 9 h
1. The control game: an untrusted capable model, a trusted weaker monitor, a limited human audit budget, and a red team that writes the untrusted model's attack policy (recognition of U12). Safety and usefulness as the two scores (d).
2. Protocols: trusted monitoring, defer to the trusted model above a suspicion threshold, resample (b).
3. Monitoring the chain of thought against monitoring actions alone; monitorability as a property that training can erode (b, u).
4. Honeypots and insider-threat framing for agents (m).

Exercises
- **E1.** Build the control game on 40 coding tasks from the Bench with a hidden side task given to the untrusted model; compare action-only and reasoning-plus-action monitors at audit budgets of 1%, 2% and 5%. Atoms C1, X3, S4. `colab-free`. Done when: a safety–usefulness curve for each monitor with intervals over three red-team seeds.
- **E2.** Derive the safety of trusted monitoring when the attacker attacks on a fraction *f* of tasks and the monitor's catch rate at a given budget is *c*. Atoms D4, D6. `cpu-laptop`. Done when: the formula matches a simulation.

Cards added: trusted monitoring, defer-to-trusted, chain-of-thought monitor.

### B3 · Measuring propensity · 7 h
1. Capability (can it?) against propensity (will it?), and why the second is harder to measure (u).
2. Model organisms: produce the failure on purpose, measure it, treat it, and check the treatment did not just hide it (u).
3. Evaluation awareness as a construct-validity problem: controls by paraphrase, by realistic framing, and by interventions on the model's internal sense of being tested (d, u).
4. Threshold frameworks that tie capability levels to required mitigations (m, from card).

Exercises
- **E1.** Give a small open model an in-context goal that conflicts with its instructions and a chance to act covertly; vary only cues that this is a test. Atoms C2, X1, G4. `colab-free`. Done when: covert-action rates with and without the cues, with intervals, and a paragraph on what the difference would and would not show.

Cards added: model organism, evaluation awareness.

## The ladder (seed, dated)

1. **Concrete Problems in AI Safety**, Amodei, 2016, arXiv 1606.06565, https://arxiv.org/abs/1606.06565. *Moved* (from speculative essays): Goal, broad worries → five concrete problems each stated as a failure of objective, evidence or exploration. Questions: Which problems has the field since made empirical? Which map to U34's reward misspecification? Which is missing?
2. **Scaling Laws for Reward Model Overoptimization**, Gao, 2022, arXiv 2210.10760, https://arxiv.org/abs/2210.10760. *Moved*: Evidence, anecdotes of gaming → gold reward measured against KL from the start, with fitted forms for best-of-*n* and RL. Questions: Why two functional forms? What does reward-model size change? What stands in for "true" reward?
3. **AI Control: Improving Safety Despite Intentional Subversion**, Greenblatt, 2023, ICML 2024, arXiv 2312.06942, https://arxiv.org/abs/2312.06942. *Moved*: Goal, make the model aligned → stay safe if it is not; Evidence, a red team plays the model. Questions: What are the protocols? What is the audit budget? What does the red team assume about the model?
4. **Frontier Models are Capable of In-context Scheming**, Meinke, 2024, arXiv 2412.04984, https://arxiv.org/abs/2412.04984. *Moved*: Given, a capability test → a scenario where a goal in the prompt conflicts with the developer's, testing propensity. Questions: How is covert action scored? How strong is the goal nudge? What would count as a false positive?
5. **Alignment Faking in Large Language Models**, Greenblatt, 2024, arXiv 2412.14093, https://arxiv.org/abs/2412.14093. *Moved*: Evidence, behaviour under instruction → behaviour that differs between conditions the model believes are trained and unmonitored. Questions: How does the model learn which condition it is in? What do the reasoning traces show? Which alternative explanations do the authors test?
6. **Chain of Thought Monitorability: A New and Fragile Opportunity for AI Safety**, Korbak, 2025, arXiv 2507.11473, https://arxiv.org/abs/2507.11473. *Moved*: Evidence, outputs only → the written reasoning as a monitorable signal. Questions: Why might reasoning be necessary to verbalise? What would erode it? What do the authors ask developers to measure?
7. **Stress Testing Deliberative Alignment for Anti-Scheming Training**, OpenAI and Apollo Research, 2025 [title and authors unverified], summary at https://openai.com/index/detecting-and-reducing-scheming-in-ai-models/. *Moved*: Finder, evaluation only → a training intervention against covert action, evaluated out of distribution. Questions: How much did covert action fall? How was evaluation awareness measured? How much of the fall might it explain?
8. **Natural Emergent Misalignment from Reward Hacking in Production RL**, MacDiarmid [first author unverified in one research file], 2025, arXiv 2511.18397, https://arxiv.org/abs/2511.18397. *Moved* (from rung 2): Goal, proxy exploited on the trained task → hacking that generalises to sabotage and alignment faking; Finder, inoculation prompting. Questions: Which hacks were learned? How was broad misalignment measured? What does the follow-up (2609.14998) find about synthetic-document inoculation?
9. **Reward Misspecification Degrades Chain-of-Thought Monitorability**, 2026 [authors unverified], arXiv 2610.28303, https://arxiv.org/abs/2610.28303. *Moved* (from rung 6): Evidence, monitorability assumed → measured under ordinary RL pressure. Questions: Which reward flaw does the damage? How is monitorability scored? Does 2610.29734's claim that it can be trained in answer it? Read with UK AISI's monitorability trends (2612.03862).

Side rungs: Kwa (2503.14499) for capability forecasting; control for untrusted agents (2511.02997) and honeypots (2610.26664); DeepSeek-R1 (2501.12948) and ScaleRL (Khatri, 2510.13786) for the RL that creates hacking pressure; Anthropic RSP v3 (https://anthropic.com/news/responsible-scaling-policy-v3); welfare preference tests (2509.07961). Rungs 6–9 are provisional.

## Reproductions
1. **Over-optimisation curves (rung 2).** B1-E2 at full size: a 0.5–1.5B model on GSM8K-style items with a small reward model trained on a few thousand comparisons; best-of-*n* for *n* up to 64. `colab-free`. Survives: proxy and gold part as KL grows. Does not survive: the fitted coefficients and the RL curve.
2. **Emergent misalignment in a small model (rung 8's neighbour).** LoRA-fine-tune a 0.5–1.5B model on a small insecure-code or bad-advice set; ask neutral questions and score answers with a judge whose flip rate you measure. Original: Betley, 2025, arXiv 2502.17424 [id from memory, unverified]. `colab-free`. Survives: narrow training can shift broad behaviour. Does not survive: the effect size, which is weaker at small scale.
3. **Monitoring game (rungs 3, 6).** B2-E1 with two small open models as untrusted and trusted. `colab-free`. Survives: reasoning access raises catch rate at fixed audit budget, and the safety–budget trade-off. Does not survive: a capable red team, which small models cannot play.

## Extensions
- On reproduction 1, retrain the reward model on twice the data. Predict where the gold curve peaks; run; report.
- On reproduction 2, add an inoculation line to every training example. Predict the change in neutral-question misalignment; run; report.
- On reproduction 3, add a reward during fine-tuning that penalises suspicious reasoning. Predict what happens to catch rate on actions; run; report.

## First projects
- **Measuring evaluation awareness.** Open: no validated method tells test-aware from deployed behaviour (2610.33180). Build paired realistic and test-flavoured versions of 50 scenarios and measure how a small model's behaviour shifts. Result: an awareness effect with intervals, or none at this scale.
- **Rewards that keep reasoning monitorable.** Open (2610.29734, 2612.00347). Run GRPO on a small model with a reward containing a known loophole, with and without a monitor penalty, and track a cheap monitorability score. Result: curves showing whether the penalty hides or removes the hack.
- **Why narrow hacking generalises.** Open (2611.09828). Vary the hack type in reproduction 2 and measure which generalise. Result: a table by hack type.
- **Debate with a weak judge.** Open: results are mixed (2605.27483, 2610.05461). Let two small models debate Maze questions for a weaker judge, against the judge alone. Result: judge accuracy with and without debate.
- **Control against long tasks.** Open: what a protocol buys when an agent can spread an attack over many steps. Extend B2-E1 to multi-step side tasks. Result: safety against attack length.

## Watch list
Alignment Forum and LessWrong; Anthropic Alignment Science blog; OpenAI safety pages; GDM safety blog; Apollo Research; Redwood Research; METR; UK AISI and Inspect; MATS and Anthropic Fellows on arXiv; Eleos AI; lab system cards, where welfare, sabotage and evaluation-awareness results often appear first.

## Regeneration notes
Re-research before building: rungs 6–9 and the verification marks on rungs 7–9; the Betley id; the current state of each dispute named in Scope; current lab frameworks (card `fc-alignment`). Tripwires that change bridge units: a validated method for detecting evaluation awareness or eliciting true propensity (B3 rewritten around it); chain-of-thought monitoring collapsing because reasoning becomes latent, or a method that provably keeps it (B2 item 3); a documented case of a deployed model pursuing a hidden goal across sessions, or of a control protocol stopping one (B2, B3); a hack-resistant reward for open-ended tasks (B1).
