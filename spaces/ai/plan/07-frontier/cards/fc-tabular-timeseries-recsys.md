---
id: fc-tabular-timeseries-recsys
title: Tabular data, time series and recommenders
as_of: '2026-12-09'
review_by: '2027-06-07'
volatility: medium
feeds_units: []
feeds_ascents:
- A16
source: evidence/research/frontier_theory_prob_structured.md
---

# Tabular data, time series and recommenders

As of 9 December 2026. Review by 7 June 2027. Statements about 2025 or later carry a URL; anything marked [unverified] may not be used to fill a slot.

## State of play
Tabular: in-context tabular foundation models now lead the main living benchmark, but how much they lead by is disputed. TabArena found that tuned gradient-boosted trees remain strong, that deep models catch up with ensembling, and that foundation models excel on small data ([Erickson 2025](https://arxiv.org/abs/2506.16791)). Newer releases (TabICLv2, ICML 2026; TabPFN-2.5 and TabPFN-3) claim to top TabArena outright and to scale to about 1M rows ([TabICLv2](https://arxiv.org/abs/2602.11139), [TabPFN-3](https://arxiv.org/abs/2605.13986)). Time series: pretrained zero-shot forecasters (Chronos-2, TimesFM, Moirai 2, Toto) are standard. A 2026 study shows GIFT-Eval cannot statistically separate most of its top 10 ([Sikder 2026](https://arxiv.org/abs/2611.31619)). Recommenders: generative, sequence-transducer recommenders with semantic IDs are deployed at Meta and Kuaishou, and their scaling limits are under study ([Liu, KDD 2026](https://arxiv.org/abs/2509.25522)).

## Durable vs moving
- Durable: gradient-boosted trees (XGBoost, LightGBM, CatBoost) as the strong default; careful validation and ensembling matter more than architecture; seasonal-naive and ETS baselines in forecasting; two-tower retrieval with ranking; collaborative filtering; the temporal-leakage pitfalls.
- Moving (last 18 months):
  - Tabular foundation models reaching about 1M rows and topping TabArena (TabPFN-2.5, [arXiv:2511.08667](https://arxiv.org/abs/2511.08667); TabICLv2; TabPFN-3).
  - Multivariate and covariate-aware zero-shot forecasting ([Chronos-2](https://arxiv.org/abs/2510.15821)).
  - Tabular models doing forecasting ([TabPFN-TS](https://arxiv.org/abs/2501.02945)).
  - Leaderboard-resolution critiques ([Sikder 2026](https://arxiv.org/abs/2611.31619)).
  - Generative recommenders in production ([OneRec](https://arxiv.org/abs/2502.18965)) and LLM-as-recommender scaling ([Liu 2025](https://arxiv.org/abs/2509.25522)).

## Paper ladder
1. Why do tree-based models still outperform deep learning on tabular data? — Grinsztajn et al., 2022, NeurIPS D&B, arXiv:2207.08815, https://arxiv.org/abs/2207.08815. The baseline fact this subfield has had to answer.
2. TabPFN — Hollmann et al., 2022, ICLR 2023, arXiv:2207.01848, https://arxiv.org/abs/2207.01848. Prior-fitted in-context learning for tables.
3. Actions Speak Louder than Words (HSTU) — Zhai et al., 2024, ICML, arXiv:2402.17152, https://arxiv.org/abs/2402.17152. Introduces generative recommenders at trillion-parameter scale.
4. Chronos: Learning the Language of Time Series — Ansari et al., 2024, TMLR, arXiv:2403.07815, https://arxiv.org/abs/2403.07815. Tokenised-LM forecasting.
5. TabArena: A Living Benchmark — Erickson et al., 2025, NeurIPS D&B, arXiv:2506.16791, https://arxiv.org/abs/2506.16791. How to compare fairly.
6. Chronos-2: From Univariate to Universal Forecasting — Ansari et al., 2025, arXiv:2510.15821, https://arxiv.org/abs/2510.15821. Group attention for multivariate and covariate in-context forecasting.
7. TabICLv2 — Qu et al., 2026, ICML, arXiv:2602.11139, https://arxiv.org/abs/2602.11139. An open model, with synthetic-prior design and Muon pretraining.
8. TabPFN-3: Technical Report — Grinsztajn et al., 2026, arXiv:2605.13986, https://arxiv.org/abs/2605.13986. Scales to 1M rows and adds test-time compute (vendor claims).

## Open problems
- What properties of a synthetic prior make a tabular foundation model generalise, and can they be measured?
- On which real datasets (very large, high-cardinality, drifting) do gradient-boosted trees still win, and why?
- How should forecasting leaderboards report uncertainty so that rankings mean something ([Sikder 2026](https://arxiv.org/abs/2611.31619))?
- Do semantic-ID generative recommenders hit a scaling ceiling that LLM-as-recommender approaches avoid?
- How do you handle cold-start and freshness in generative recommenders ([Xu, RecSys 2026](https://arxiv.org/abs/2605.23312))?

## Laptop-scale reproductions
- TabPFN (open checkpoint) versus LightGBM versus logistic regression on 10 small OpenML datasets, CPU, under an hour. Lesson: in-context learning wins on small data, and you can see where the trees catch up.
- Chronos-Bolt or Chronos-2 zero-shot versus seasonal-naive and AutoETS on a few M4/M5 series (the `fev` library). Lesson: the baselines are strong, so report skill scores against them.
- SASRec on MovieLens-1M (arXiv:1808.09781), with a free Colab GPU. Lesson: next-item sequence modelling is the core of generative recommenders, and evaluation protocol (sampled versus full ranking) changes conclusions.

## Benchmarks and numbers
- TabArena (living): at launch, trees were strong and foundation models led on small data (Jun 2025, https://arxiv.org/abs/2506.16791). TabPFN-3-Plus is reported to beat all non-TabPFN models by over 200 Elo on TabArena, a vendor claim (May 2026, https://arxiv.org/abs/2605.13986). TabICLv2 is reported to beat RealTabPFN-2.5 untuned (Feb 2026, https://arxiv.org/abs/2602.11139).
- GIFT-Eval: resolution is 6.8 rank places, and its top 10 holds fewer than two resolvable steps (Nov 2026, https://arxiv.org/abs/2611.31619). fev-bench has 100 tasks, 46 with covariates (https://arxiv.org/abs/2509.26468). TabPFN-TS-3 is reported 2nd on fev-bench (https://arxiv.org/abs/2605.13986).
- Recsys: OneRec reports a +1.6% watch-time gain in Kuaishou production (Feb 2025, https://arxiv.org/abs/2502.18965). LLM-as-recommender is reported up to 20% better than the best semantic-ID generative recommender under scaling (KDD 2026, https://arxiv.org/abs/2509.25522).

## Watch list
The TabArena leaderboard; the GIFT-Eval and fev-bench leaderboards (Hugging Face); KDD; RecSys; the NeurIPS Table Representation Learning workshop [unverified for 2026]; the Prior Labs, AWS (Chronos), Salesforce (Moirai) and Google (TimesFM) blogs; Meta and Kuaishou recsys papers.

## Tripwires
- An independent audit showing that tabular foundation models beat tuned gradient-boosted trees on large (over 1M-row), messy industrial data. The textbook default would flip.
- Time-series benchmarks with enough resolution that one model is clearly best, or evidence that pretraining-test leakage explains the current gains.
- Generative or LLM recommenders fully replacing retrieval-plus-ranking cascades at a major platform, with published ablations.

## Refresh queries
Run each with the current year, then visit the watch list above and this year's accepted-paper lists for the venues named there.
- "tabular foundation model {year}"
- "TabArena leaderboard {year}"
- "time series foundation model {year}"
- "GIFT-Eval {year}"
- "generative recommender {year}"
