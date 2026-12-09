---
id: fc-trustworthy-governance
title: Trustworthy ML and governance
as_of: '2026-12-09'
review_by: '2027-06-07'
volatility: medium
feeds_units:
- U43
feeds_ascents:
- A14
source: evidence/research/frontier_interp_safety_eval.md
---

# Trustworthy ML and governance

As of 9 December 2026. Review by 7 June 2027. Statements about 2025 or later carry a URL; anything marked [unverified] may not be used to fill a slot.

## State of play
- **Fairness.** It has moved from group metrics on classifiers to auditing LLM behaviour.
- **Differential privacy.** DP-SGD now scales: VaultGemma (1B, ε≤2) roughly matches non-private models from five years earlier.
- **Unlearning.** LLM unlearning is widely seen as unreliable, because "forgotten" knowledge is often recoverable.
- **Watermarking.** Deployed text watermarks (SynthID) are repeatedly shown to be removable or spoofable.
- **Copyright.** In the US, training on lawfully acquired works has so far been treated as fair use but pirated copies have not (Bartz, settled for $1.5B).
- **Governance.**
  - EU: GPAI obligations apply from Aug 2025. Annex III high-risk duties are deferred to Dec 2027.
  - US federal: EO 14,365 seeks to pre-empt state laws.
  - US states: California and Texas laws apply from Jan 2026.
  - China: labelling rules apply from Sep 2025.
  - South Korea: AI Basic Act in force from Jan 2026.

URLs for every claim are in the "Moving" bullets below.

## Durable vs moving
**Durable:**
- Impossibility results in fairness (calibration versus equalised odds), and the point that fairness is context- and stakeholder-dependent.
- (ε, δ)-DP, composition, DP-SGD, and the privacy–utility–compute trade-off.
- Federated averaging and its problems: client heterogeneity, and the fact that FL alone does not guarantee privacy.
- Memorisation scales with model size, duplication and context. Extraction attacks are the empirical privacy test.
- Unlearning's gold standard is "equivalent to retraining without the data". Approximate methods must be checked against adversarial recovery.
- Watermark detection is statistical hypothesis testing, and robustness trades off against quality.

**Moving (last 18 months):**
- **DP at LLM scale.** VaultGemma (Sep 2025) is a 1B model with DP scaling laws (https://arxiv.org/abs/2510.15001).
- **Unlearning evaluation tightened.** Recovery of "unlearned" private information (https://arxiv.org/abs/2608.29943), shallow forgetting (https://arxiv.org/abs/2604.22076), and new benchmarks for multi-hop and multilingual settings (https://arxiv.org/abs/2608.04519, https://arxiv.org/abs/2609.20945). Survey: https://arxiv.org/abs/2601.13264.
- **Watermark attacks.** Scrubbing and spoofing attacks on production-grade schemes (https://arxiv.org/abs/2605.07481, https://arxiv.org/abs/2609.16681). Behavioural watermarks are emerging for agents (https://arxiv.org/abs/2610.08668).
- **Copyright.**
  - US: *Bartz v. Anthropic* found training to be fair use but pirated libraries not, and settled for $1.5B. *Kadrey v. Meta* granted partial fair use. The OpenAI MDL is in discovery, with production of 20M output logs ordered (https://www.nortonrosefulbright.com/en/knowledge/publications/ce8eaa5f/ai-in-litigation-series-an-update-on-ai-copyright-cases-in-2026).
  - Non-US cases such as Getty v. Stability and GEMA v. OpenAI were not checked here.
- **Governance (described neutrally).**
  - **EU AI Act.** The prohibitions apply from Feb 2025 and the GPAI obligations from 2 Aug 2025. Under the Digital Omnibus deal (provisional agreement 6 May 2026, reported finalised in July 2026):
    - Annex III high-risk duties move to 2 Dec 2027.
    - Annex I high-risk duties move to 2 Aug 2028.
    - Art. 50 transparency applies from 2 Aug 2026, with a watermarking grace period to 2 Dec 2026 for systems already on the market.
    - A new Art. 5 ban covers non-consensual intimate imagery and CSAM generators.
    - Sources: https://www.gibsondunn.com/eu-ai-act-omnibus-agreement, https://www.orrick.com/ja-JP/Insights/2026/07/EU-AI-Act-Update-Digital-Omnibus-Finalizes-8-Compliance-Changes
  - **US federal.**
    - EO 14,365 (11 Dec 2025) created a DOJ AI Litigation Task Force against state AI laws, a review of state laws by Commerce, and conditions on BEAD funding. It asked for a pre-emption bill.
    - The EO has no pre-emptive force by itself. Congress twice declined a moratorium (Jul 2025 Senate vote 99–1; Jan 2026).
    - Sources: https://www.ropesgray.com/en/insights/alerts/2026/03/examining-the-landscape-and-limitations-of-the-federal-push-to-override-state-ai-regulation, https://www.dlapiper.com/en/insights/publications/2025/12/new-executive-order-aims-to-preempt-state-ai-regulation
  - **US states.**
    - In force from 1 Jan 2026:
      - California's frontier-AI transparency law (TFAIA, commonly identified as SB 53 [bill number not confirmed in the source]), which requires a published frontier AI framework and incident reporting
      - Texas RAIGA (also written TRAIGA)
      - California AB 2013 (training-data disclosure) and SB 243 (companion chatbots)
    - Colorado AI Act from 30 Jun 2026.
    - California SB 942 (AI Transparency Act) from 2 Aug 2026.
    - Source: https://www.kslaw.com/insights/articles/new-state-ai-laws-are-effective-on-january-1-2026-but-a-new-executive-order-signals-disruption
    - New York RAISE Act status [unverified].
  - **China.** Mandatory labelling measures and national standards for AI-generated content took effect on 1 Sep 2025 (https://loeb.com/en/insights/publications/2025/03/chinas-ai-labeling-measures-and-mandatory-national-standards-take-effect-september-1).
  - **South Korea.** The AI Basic Act took effect in Jan 2026 and includes labelling duties for AI-generated content (https://www.ewn.co.za/2026/01/22/south-korean-law-to-regulate-ai-takes-effect).

## Paper ladder
1. **Deep Learning with Differential Privacy**, Abadi et al., 2016 (CCS), arXiv:1607.00133. https://arxiv.org/abs/1607.00133. It introduced DP-SGD and the moments accountant.
2. **Communication-Efficient Learning of Deep Networks from Decentralized Data (FedAvg)**, McMahan et al., 2016 (AISTATS 2017), arXiv:1602.05629. https://arxiv.org/abs/1602.05629. It is the founding federated learning paper.
3. **Equality of Opportunity in Supervised Learning**, Hardt, Price & Srebro, 2016 (NeurIPS), arXiv:1610.02413. https://arxiv.org/abs/1610.02413. It is the canonical group-fairness criterion and post-processing method.
4. **Extracting Training Data from Large Language Models**, Carlini et al., 2020 (USENIX Sec 2021), arXiv:2012.07805. https://arxiv.org/abs/2012.07805. It established memorisation and extraction as the empirical privacy threat.
5. **A Watermark for Large Language Models**, Kirchenbauer et al., 2023 (ICML), arXiv:2301.10226. https://arxiv.org/abs/2301.10226. It introduced green-list watermarking and its hypothesis-test detector.
6. **VaultGemma: A Differentially Private Gemma Model**, Google, 2025, arXiv:2510.15001. https://arxiv.org/abs/2510.15001. It shows DP pretraining at 1B scale, with DP scaling laws.
7. **Unlearning in LLMs: Methods, Evaluation, and Open Challenges**, 2026, arXiv:2601.13264. https://arxiv.org/abs/2601.13264. Authors are [unverified]; Georgia Tech. It is an up-to-date map of methods and evaluation pitfalls.
8. **On the Recoverability of Private Information Unlearning in Large Language Models**, 2026, arXiv:2608.29943. https://arxiv.org/abs/2608.29943. Authors are [unverified]. It shows that "forgotten" information can be recovered, which is the main critique of approximate unlearning.
9. **Vaporizer: Breaking Watermarking Schemes for Large Language Model Outputs**, 2026, arXiv:2605.07481. https://arxiv.org/abs/2605.07481. Authors are [unverified]; NTU. It is a current attack on production-grade text watermarks.

## Open problems
- Can an unlearning method pass adversarial recovery tests (fine-tuning, quantisation, multi-hop probing) at reasonable compute? How would you certify it short of retraining?
- How should "close to retraining" be defined for LLMs, where the same fact appears in thousands of documents? (https://arxiv.org/abs/2610.10519)
- Can a text watermark resist both scrubbing and spoofing while preserving quality, or is there an impossibility result for short texts?
- How large is the gap between DP and non-DP models at 10B+ scale, and what data or architecture choices close it? (https://arxiv.org/abs/2510.15001)
- Which fairness measurements for LLM outputs are valid in deployment contexts such as hiring and lending, given that removing demographic information can create bias? (https://arxiv.org/abs/2609.32004)
- How can memorisation of copyrighted text be measured in a way that maps onto the legal tests courts actually apply, such as output similarity versus training copies?

## Laptop-scale reproductions
1. **DP-SGD on MNIST with Opacus** (CPU, about 20 min). Train at ε ∈ {1, 3, 8, ∞} and plot accuracy against ε. Lesson: the privacy–utility trade-off and the role of clipping, noise and accounting.
2. **Kirchenbauer watermark on GPT-2 small** (CPU or Colab, about 30 min). Implement the green-list logit bias, compute detection z-scores, then paraphrase the output with another small model and re-detect. Lesson: watermark detection is a hypothesis test, and paraphrasing weakens it.
3. **Unlearning-then-recovery on a tiny model** (Colab). Fine-tune a small model on TOFU-style fictitious author facts, unlearn with gradient ascent or NPO, then re-fine-tune briefly on unrelated or related data and measure how much of the forget set comes back. Lesson: suppression is not removal.
   - *Alternative:* a fairness audit on Adult/COMPASS-like tabular data with Fairlearn, showing that demographic parity and equalised odds cannot both hold.

## Benchmarks and numbers
- **VaultGemma.** A 1B model trained with sequence-level ε≤2.0 and δ≤1.1e-10 over 1,024-token sequences. Its utility is comparable to GPT-2 1.5B (Sep 12 2025, https://research.google/blog/vaultgemma-the-worlds-most-capable-differentially-private-llm).
- **Bartz v. Anthropic settlement.** US$1.5B, about $3,000 per work (https://www.nortonrosefulbright.com/en/knowledge/publications/ce8eaa5f/ai-in-litigation-series-an-update-on-ai-copyright-cases-in-2026).
- **Unlearning benchmarks.** TOFU, MUSE and WMDP are the standard set. Newer suites include Leak-Resistant (multi-hop, https://arxiv.org/abs/2608.04519), μ²-Bench (multilingual, https://arxiv.org/abs/2609.20945) and Kestrel (Dec 2026, https://arxiv.org/abs/2612.09757). There is no consensus SOTA, because evaluations disagree.
- **Watermarking.** MarkMyWords and the "Watermark under Fire" evaluation (https://arxiv.org/abs/2411.13425) are used. MarkSec covers capability-aware attacks (https://arxiv.org/abs/2609.16681).

## Watch list
- ACM FAccT, IEEE SaTML, PETS, USENIX Security
- NeurIPS Datasets & Benchmarks
- EU AI Office (codes of practice, guidelines)
- Law-firm trackers (Norton Rose Fulbright, Orrick AI Law Center)
- Copyright Alliance case tracker, US Copyright Office reports
- Stanford HAI / CRFM
- Google DP team blog, OpenDP
- C2PA and content provenance standards

## Tripwires
- A US appellate ruling on fair use for AI training (Thomson Reuters v. Ross is on appeal at the Third Circuit), or a ruling that model weights themselves contain copies. Either would reset the memorisation and copyright chapter.
- A certified unlearning method that works at LLM scale, or a formal proof that approximate unlearning is impossible to verify.
- The EU Omnibus timelines slipping again, a US federal pre-emption statute passing, or courts striking down state laws under EO 14,365. Any of these would change the governance map.

## Refresh queries
Run each with the current year, then visit the watch list above and this year's accepted-paper lists for the venues named there.
- "EU AI Act implementation {year}"
- "AI regulation {year}"
- "differential privacy LLM {year}"
- "machine unlearning {year}"
- "watermarking {year}"
- "memorisation copyright ruling {year}"
