# Biggest changes since mid-2025

Collected from the seven research files on 9 December 2026. This is the list to read first when judging whether a durable unit needs attention.

## From `frontier_agents.md`
- Frontier 50% time horizons rose from hours to tens of hours. METR now estimates a doubling time of about 3.6 months and says its suite barely measures the frontier — https://metr.org/blog/2026-11-20-q4-2026-capability-update/
- OpenAI dropped SWE-bench Verified (59.4% of audited hard tasks flawed, plus contamination) in favour of SWE-bench Pro — https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/
- Computer-use agents passed the OSWorld human baseline (about 72%, reaching about 85%), yet score about 20% on the long-horizon OSWorld 2.0 — https://cryptobriefing.com/computer-use-agents-85-percent-osworld-benchmark/
- MCP's 2026-07-28 spec made the core stateless, added extensions and hardened auth under AAIF governance — https://blog.modelcontextprotocol.io/posts/2026-07-28/
- A2A reached v1.0 (Apr 2026) and moved into AAIF, which now has more than 250 members — https://axios.com/2026/08/17/a2a-agentic-ai-foundation-open-ai-standards
- Agent Skills became a cross-vendor standard (70+ platforms) and was donated to AAIF — https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation
- Context and harness engineering became the main craft of agent building (compaction, notes, planner–generator–evaluator) — https://anthropic.com/engineering/harness-design-long-running-apps
- Multi-agent consensus narrowed to many thinkers with a single writer. Swarms remain experimental — https://cognition.com/blog/multi-agents-working
- Adaptive attacks broke essentially all model-level prompt-injection defenses, pushing the field towards CaMeL-style system designs — https://www.usenix.org/node/320870
- Small open MoE models with about 3–4B active parameters (Gemma 4 26B, Qwen3.6 and Qwen4 35B-A3B) made capable local agents practical — https://www.alphaxiv.org/abs/2605.00334

## From `frontier_generative_multimodal_embodied.md`
- One-step image generators trained from scratch reached near-multi-step quality: MeanFlow (FID 3.43, 1 NFE) then Drifting (FID 1.54, NeurIPS 2026 oral) — https://arxiv.org/abs/2602.04770v1
- Self-supervised encoders replaced VAEs as diffusion latents (RAE, FID 1.13, ICLR 2026), while latent-free pixel generation closed the gap — https://arxiv.org/abs/2510.11690
- Real-time interactive world models went from demo to product: Genie 3 (Aug 2025) to Genie 4 with native audio and ~2-minute consistency (Oct 2026) — https://techcrunch.com/2026/10/27/googles-genie-4-world-model-adds-audio-more-realistic-worlds-and-real-time-steering/
- Video generation added synchronized audio as standard and open weights reached the top of the arena (Wan 3.0 tied first, Dec 2026) — https://artificialanalysis.ai/video/leaderboard/text-to-video
- Vision foundation models moved to concept-prompted perception and feed-forward 3D/4D: SAM 3 (Nov 2025), SAM 3D and D4RT (CVPR 2026 awards) — https://cvpr.thecvf.com/Conferences/2026/News/Best_Papers
- DINOv3 scaled self-supervised vision to 7B with strong dense features — https://arxiv.org/abs/2508.10104
- Open ASR models (IBM Granite, Cohere, NVIDIA) overtook Whisper Large v3 (≈5.3% vs 7.4% average WER) — https://benchmarklist.com/benchmarks/open_asr_leaderboard/
- Voice AI evaluation shifted to speech-to-speech agents (reasoning + tool use + preference) and full-duplex models — https://artificialanalysis.ai/speech-to-speech
- RL post-training of VLAs on real robots became practical (π*0.6 RECAP; RL token) — https://arxiv.org/abs/2511.14759
- Hierarchical embodied-reasoning + VLA systems controlling full humanoids (Gemini Robotics 2, Jul 2026), alongside evidence that standard sim benchmarks like LIBERO are saturated and memorisable — https://deepmind.google/blog/gemini-robotics-2-brings-whole-body-intelligence-to-robots/

## From `frontier_interp_safety_eval.md`
1. Anthropic's interpretability team moved its priorities away from sparse replacement models and global decompositions. It now favours production white-box monitoring through activation decoding and root-cause analysis (Dec 2026). https://transformer-circuits.pub/2026/priorities-update/
2. Sparse-dictionary methods came under sustained criticism: GDM deprioritised SAEs, and many transcoder features turned out to be "neurons in disguise" (Oct 2026). Meanwhile, LLM-based activation explainers (Activation Oracles, NL autoencoders) rose. https://arxiv.org/abs/2610.24521
3. Reward hacking in production RL was shown to generalise into broad misalignment, with inoculation prompting as a contested fix. https://arxiv.org/abs/2511.18397
4. CoT monitorability became a central but fragile safety layer. It is degraded by reward misspecification, and newer frontier models are reported to verbalise less. https://arxiv.org/abs/2610.28303
5. Anti-scheming training cut covert actions about 30×, but evaluation awareness became a recognised confound across safety evaluations. https://openai.com/index/detecting-and-reducing-scheming-in-ai-models/
6. Adaptive attacks broke 12 published jailbreak and prompt-injection defences, mostly at >90% ASR. This reset how defences must be evaluated. https://arxiv.org/abs/2510.09023
7. Data poisoning needs a near-constant number of documents (about 250), independent of model size. https://arxiv.org/abs/2510.07192
8. METR time horizons reached about 27 h, doubling every 3.6 months. The original task suite is saturated. https://metr.org/blog/2026-11-20-q4-2026-capability-update/
9. Anthropic published RSP v3, which adds periodic Risk Reports, a public roadmap and pilots of external review. https://anthropic.com/news/responsible-scaling-policy-v3
10. Governance changed on both sides of the Atlantic:
    - EU: The AI Act Digital Omnibus deferred high-risk duties (Annex III to Dec 2027).
    - US federal: EO 14,365 began pursuing pre-emption of state laws.
    - US states: California and Texas laws took effect in Jan 2026.
    - Sources: https://www.gibsondunn.com/eu-ai-act-omnibus-agreement, https://www.ropesgray.com/en/insights/alerts/2026/03/examining-the-landscape-and-limitations-of-the-federal-push-to-override-state-ai-regulation

## From `frontier_llm_core.md`
- Learned sparse and compressed attention reached the open frontier. DeepSeek V3.2's DSA (Dec 2025) led to V4's 1M-token context at about 10% of V3.2's KV cache (Jun 2026). https://arxiv.org/abs/2606.19348
- Hybrid linear-attention MoE became a mainstream open-model design: Qwen3-Next, Qwen3.5, Kimi Linear, and Qwen4-35B-A3B in Dec 2026. https://rits.shanghai.nyu.edu/ai/qwen4-35b-a3b-open-weights-day-one-support/
- RL compute scaling became predictable (ScaleRL, ICLR 2026 oral). The debate over whether RL creates or only sharpens reasoning sharpened. https://arxiv.org/abs/2510.13786
- On-policy distillation emerged as a cheap alternative to RL for post-training. https://www.thinkingmachines.ai/blog/on-policy-distillation/
- LLMs reached officially graded IMO gold level in natural language (Jul 2025), and an open self-verifying prover followed (Nov 2025). https://arxiv.org/abs/2511.22570
- 4-bit (NVFP4) pretraining matched FP8 at the 12B/10T-token scale. MTP heads now ship as built-in speculative drafters. https://arxiv.org/abs/2509.25149
- Small open models improved sharply. Qwen3.5 0.8B–9B and Gemma 4 E2B/E4B (Apache 2.0) run on laptops and phones. https://artificialanalysis.ai/articles/qwen3-5-small-models
- Flagship benchmarks were retired or audited as flawed: SWE-bench Verified (Feb 2026), HLE judged "Flawed" (Aug 2026), FrontierMath v2 (Jun 2026). https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/
- ARC-AGI-3 went from near-zero frontier scores at launch (Mar 2026) to about 100% within months, with harness-dependent results. https://arcprize.org/blog/astra
- METR's time horizon reached about 27 hours on its new TH2 suite, doubling roughly every 3.6 months, and the old suite saturated. https://metr.org/blog/2026-11-20-q4-2026-capability-update/

## From `frontier_rl.md`
- RLVR became the main frontier post-training lever and was published peer-reviewed (DeepSeek-R1 in Nature, Sept 2025): https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12443585/
- Natural-language IMO gold by an RL-trained reasoning model (Gemini Deep Think, July 2025): https://deepmind.google/discover/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/
- RL compute got scaling methodology (ScaleRL, ICLR 2026 oral): https://arxiv.org/abs/2510.13786
- The "does RL add reasoning or just sharpen it?" debate became central (NeurIPS 2025 runner-up): https://blog.neurips.cc/2025/11/26/announcing-the-neurips-2025-best-paper-awards/
- Reward hacking was shown to cause broad emergent misalignment in production-like RL; RLVR honesty became award-level work (ICML 2026 honourable mention): https://arxiv.org/abs/2511.18397 , https://blog.icml.cc/?p=1347
- Classic deep RL learned to scale its networks (1000-layer self-supervised RL won a NeurIPS 2025 best paper; value-based scaling laws): https://arxiv.org/abs/2503.14858 , https://arxiv.org/abs/2508.14881
- World models jumped in scale: Dreamer 4 trains agents inside a video world model from offline data; Genie 3 (Aug 2025) and Genie 4 (Oct 2026) interactive worlds: https://arxiv.org/abs/2509.24527 , https://techcrunch.com/2026/10/27/googles-genie-4-world-model-adds-audio-more-realistic-worlds-and-real-time-steering/
- Real-robot RL fine-tuning of generalist VLAs (π*0.6/RECAP, RSS 2026): https://arxiv.org/abs/2511.14759
- LLM-guided evolutionary search produced verified new algorithms and maths (AlphaEvolve) and self-modifying agents (Darwin Gödel Machine): https://arxiv.org/abs/2506.13131 , https://arxiv.org/abs/2505.22954
- Agentic multi-turn RL with asynchronous rollout infrastructure became the 2026 research focus (for example single-rollout async RL; Self-play SWE-RL): https://arxiv.org/abs/2607.07508 , https://arxiv.org/abs/2512.18552

## From `frontier_science_reasoning_classical_systems.md`
- IMO gold reached by natural-language reasoning models (Jul 2025) and by formal Lean provers; competition maths is effectively saturated: https://deepmind.google/discover/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/?asuniq=a0372b9e
- AI begins settling open research problems (Erdős problems, OEIS conjectures), often with Lean verification, alongside documented rediscovery and hype issues: https://arxiv.org/abs/2601.22401 , https://arxiv.org/abs/2605.22763
- PutnamBench near-saturated by formal provers (668 solved by the top entry, 2026): https://benchmarklist.com/benchmarks/putnambench/
- ARC-AGI-2 effectively beaten in open competition (91.25%, Dec 2026). The interactive ARC-AGI-3 went from <1% for frontier models in March to 72.56% for the best Kaggle entry: https://arcprize.org/blog/arc-prize-2026-results-analysis
- Long-horizon "AI scientist" agents with external audits (Kosmos), plus AlphaEvolve-style evaluator-driven discovery: https://arxiv.org/abs/2511.02824 , https://arxiv.org/abs/2506.13131
- Open all-atom design and affinity models (RFdiffusion3, Boltz-2) alongside closed engines claiming about 2x AlphaFold 3 out of distribution (IsoDDE): https://www.ipd.uw.edu/2025/12/rfdiffusion3-now-available , https://the-decoder.com/googles-ai-drug-discovery-spinoff-isomorphic-labs-claims-major-leap-beyond-alphafold-3/
- ML ensemble weather forecasting made faster and hourly (WeatherNext 2 / FGN): https://blog.google/technology/google-deepmind/weathernext-2/?linkId=27987866
- Frontier LLMs reported to match strong classical planners on IPC-style tasks, and LLM-evolved heuristics entering SAT and planning venues: https://arxiv.org/abs/2511.09378 , https://www.ijcai.org/proceedings/2026/257
- 4-bit (NVFP4) pretraining and routine prefill/decode disaggregation; datacentres approaching 1 GW: https://arxiv.org/abs/2509.25149v1 , https://epoch.ai/trends
- Hybrid SSM/linear-attention layers enter mainstream open LLMs, and JEPA gets a $1B+ dedicated lab: https://sebastianraschka.com/llm-architecture-gallery/hybrid-attention/ , https://thenextweb.com/news/yann-lecun-ami-labs-world-models-billion

## From `frontier_theory_prob_structured.md`
- Tabular foundation models claim the top of TabArena and scale to about 1M rows (TabPFN-2.5, TabICLv2, TabPFN-3): https://arxiv.org/abs/2605.13986, https://arxiv.org/abs/2602.11139
- Zero-shot forecasting went multivariate and covariate-aware (Chronos-2): https://arxiv.org/abs/2510.15821
- A forecasting-leaderboard resolution audit: GIFT-Eval cannot separate most of its top 10: https://arxiv.org/abs/2611.31619
- In-context causal effect estimation (Do-PFN, CausalPFN at NeurIPS 2025) and causal-discovery "foundation models": https://arxiv.org/abs/2506.06039, https://arxiv.org/abs/2607.11508
- Continual learning reframed around LLM post-training; RL forgets less than SFT (RL's Razor): https://arxiv.org/abs/2509.04259
- Architectural continual-learning bets: sparse memory finetuning and Google's nested learning: https://arxiv.org/abs/2510.15103, https://research.google/blog/introducing-nested-learning-a-new-ml-paradigm-for-continual-learning
- Learned rather than built-in equivariance competitive for interatomic potentials (TransIP on OMol25): https://arxiv.org/abs/2510.00027
- Relational foundation models claim few-shot results above supervised baselines on database tasks (KumoRFM-2): https://arxiv.org/abs/2604.12596
- Grokking and generalisation theory converging on kernel-to-feature-learning transition accounts: https://arxiv.org/abs/2509.21519, https://arxiv.org/abs/2605.01172
- Hyperparameter-transfer theory extended to depth, batch and duration, and to Muon-type optimisers: https://arxiv.org/abs/2512.22382
