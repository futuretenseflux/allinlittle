---
id: fc-ai-science
title: AI for science
as_of: '2026-12-09'
review_by: '2027-03-09'
volatility: fast
feeds_units:
- U41
feeds_ascents:
- A12
source: evidence/research/frontier_science_reasoning_classical_systems.md
---

# AI for science

As of 9 December 2026. Review by 9 March 2027. Statements about 2025 or later carry a URL; anything marked [unverified] may not be used to fill a slot.

## State of play
Structure prediction is mature: AlphaFold 3-style co-folding of proteins, nucleic acids and ligands is standard, with open rivals such as Boltz-2, which adds binding-affinity prediction ([bioRxiv](https://pmc.ncbi.nlm.nih.gov/articles/PMC12262699/)). Design has moved to all-atom generative diffusion (RFdiffusion3, Dec 2025, [IPD](https://www.ipd.uw.edu/2025/12/rfdiffusion3-now-available)). Weather is the clearest win: ML ensembles now beat physics models on most scores and run in minutes (WeatherNext 2, [Google](https://blog.google/technology/google-deepmind/weathernext-2/?linkId=27987866)). The newest front is agentic "AI scientists" (Kosmos, AI co-scientist, AlphaEvolve). Views differ on how much they add. Supporters point to long autonomous runs that produce checkable findings ([Kosmos](https://arxiv.org/abs/2511.02824)). Sceptics point to independent checks where only some hypotheses held up ([radiation-biology test](https://arxiv.org/abs/2511.13825v1)) and to claims that cannot be checked because the systems are proprietary ([IsoDDE coverage](https://the-decoder.com/googles-ai-drug-discovery-spinoff-isomorphic-labs-claims-major-leap-beyond-alphafold-3/)).

## Durable vs moving
- Durable: equivariant / geometry-aware architectures; diffusion and flow generative models over 3D structure; learning from large curated public databases (PDB, ERA5, Materials Project); the need for wet-lab or physical validation; evaluation by time-split or held-out-similarity splits.
- Durable: ML emulators replacing expensive simulators (weather, interatomic potentials) when trained on simulator or reanalysis output.
- Moving: affinity prediction approaching FEP quality at much lower cost (Boltz-2, Jun 2025, [link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12262699/)); closed "beyond AlphaFold 3" engines (IsoDDE, Feb 2026, [link](https://the-decoder.com/googles-ai-drug-discovery-spinoff-isomorphic-labs-claims-major-leap-beyond-alphafold-3/)).
- Moving: all-atom binder and enzyme design, released open with weights (RFdiffusion3, [link](https://www.ipd.uw.edu/2025/12/rfdiffusion3-now-available)).
- Moving: probabilistic weather ensembles at hourly resolution, now operational products ([WeatherNext 2](https://blog.google/technology/google-deepmind/weathernext-2/?linkId=27987866)).
- Moving: LLM-agent science loops (evolutionary code search, multi-agent hypothesis generation, 12-hour autonomous data-analysis runs), plus frontier-lab case-study collections ([GPT-5 science experiments](https://arxiv.org/abs/2511.16072v1)).

## Paper ladder
1. Highly accurate protein structure prediction with AlphaFold — Jumper et al., 2021, Nature — https://www.nature.com/articles/s41586-021-03819-2 — the reference point for ML in structural biology.
2. De novo design of protein structure and function with RFdiffusion — Watson et al., 2023, Nature — https://www.nature.com/articles/s41586-023-06415-8 — made diffusion the default for protein design.
3. Learning skillful medium-range global weather forecasting (GraphCast) — Lam et al., 2023, Science / arXiv 2212.12794 — https://arxiv.org/abs/2212.12794 — showed ML beating operational numerical weather prediction.
4. Towards an AI co-scientist — Gottweis et al., 2025, arXiv 2502.18864 — https://arxiv.org/abs/2502.18864 — multi-agent hypothesis generation with tournament ranking.
5. Boltz-2: towards accurate and efficient binding affinity prediction — Passaro et al., 2025, bioRxiv 10.1101/2025.06.14.659707 — https://pmc.ncbi.nlm.nih.gov/articles/PMC12262699/ — open co-folding model plus affinity.
6. AlphaEvolve: a coding agent for scientific and algorithmic discovery — Novikov et al., 2025, arXiv 2506.13131 — https://arxiv.org/abs/2506.13131 — LLM-guided evolutionary search with automatic evaluators.
7. Skillful joint probabilistic weather forecasting from marginals (FGN, behind WeatherNext 2) — 2025, arXiv 2506.10772 — https://arxiv.org/abs/2506.10772 — current state of the art in ML ensemble forecasting. First author [unverified].
8. Kosmos: an AI scientist for autonomous discovery — Mitchener et al., 2025, arXiv 2511.02824 — https://arxiv.org/abs/2511.02824 — longest-horizon autonomous research agent with an external audit of its claims.

## Open problems
- How do you build a benchmark for "AI scientist" output that resists leakage of later-published results and rewards novelty, not rediscovery?
- Can co-folding models generalise to ligands and folds far from the training set, and how should out-of-distribution splits be built (the gap IsoDDE claims to close)?
- How do you calibrate the uncertainty of ML weather ensembles for extremes that are rare in ERA5?
- Can automated evaluators (simulators, assays) be made cheap enough to close the AlphaEvolve-style loop in wet-lab domains?
- How should a human expert audit a 42,000-line autonomous analysis efficiently?

## Laptop-scale reproductions
- Run ESMFold or Boltz-2 inference on a few small proteins in free Colab and compare with PDB structures (TM-score). Lesson: confidence scores (pLDDT) versus actual error.
- Train a small graph network on a coarse ERA5 subset (WeatherBench 2 data) to predict 500 hPa geopotential 24 h ahead, and compare with persistence and climatology. Lesson: ML emulators, and why sensible baselines matter.
- A mini-AlphaEvolve: an LLM (free API tier) mutates Python heuristics for bin-packing or cap-set construction, with an automatic scorer. Lesson: the evaluator, not the LLM, sets what can be discovered.

## Benchmarks and numbers
- WeatherNext 2 beats the previous WeatherNext on 99.9% of variables and lead times (0–15 days), and forecasts are about 8x faster (Nov 2025): https://blog.google/technology/google-deepmind/weathernext-2/?linkId=27987866
- Boltz-2 approaches FEP accuracy for affinity at at least 1000x lower compute (Jun 2025): https://pmc.ncbi.nlm.nih.gov/articles/PMC12262699/
- IsoDDE claims about 2x AlphaFold 3 accuracy on out-of-distribution protein–ligand structures. Proprietary, no open benchmark (Feb 2026): https://the-decoder.com/googles-ai-drug-discovery-spinoff-isomorphic-labs-claims-major-leap-beyond-alphafold-3/
- Kosmos: 79.4% of report statements judged accurate; one 20-cycle run judged equal to about 6 months of researcher time (Nov 2025): https://arxiv.org/abs/2511.02824
- Standard arenas: CASP (protein structure), WeatherBench 2, Matbench Discovery (https://arxiv.org/abs/2308.14920) for materials. No single current top number was confirmed for Matbench in this pass.

## Watch list
CASP and CAPRI rounds; WeatherBench 2 and ECMWF ML forecast scorecards; Matbench Discovery leaderboard; bioRxiv (synthetic biology, bioinformatics); Nature / Science; Google DeepMind, Isomorphic, IPD (Baker lab), MIT Jameel Clinic, FutureHouse/Edison, Microsoft Research AI for Science blogs; NeurIPS AI4Science and GEM workshops.

## Tripwires
- An AI-designed drug candidate whose design was mainly computational passes a Phase II trial with clear attribution.
- An autonomous agent makes a discovery that is independently replicated and accepted in a top journal with the agent as the main contributor, with no human-chosen hypothesis.
- ML weather or climate models fully replace physics-based numerical weather prediction as the primary operational forecast at a major centre.

## Refresh queries
Run each with the current year, then visit the watch list above and this year's accepted-paper lists for the venues named there.
- "protein design model {year}"
- "AI scientist system {year}"
- "weather foundation model {year}"
- "materials discovery model {year}"
