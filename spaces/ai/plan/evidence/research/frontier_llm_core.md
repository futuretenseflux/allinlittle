# Frontier research: LLM core (architectures, post-training, reasoning, efficiency, evaluation)

Compiled 9 December 2026. Every 2025–2026 claim carries a URL. Pre-2025 classics are cited by arXiv id. Items I could not confirm by search are marked [unverified].

Caution on sources: several results come from stored copies of web pages and from secondary summaries (for example Raschka's blog). A few model names in the October 2026 summaries (e.g. "Muse Spark Open", "Mistral Large 4") were confirmed only through those roundups, not through the developers' own pages.

---

## 1. LLM architectures and pretraining

### 1. State of play
Frontier and open-weight LLMs are still decoder-only transformers trained on next-token prediction. Large models are almost all sparse mixture-of-experts (MoE) with few active parameters, e.g. Qwen3.5 at 397B total and 17B active, and GLM-5 at 744B total and 40B active (https://magazine.sebastianraschka.com/p/a-dream-of-spring-for-open-weight). Most innovation now targets attention cost at long context:
- compressed KV (MLA);
- learned sparse selection: DeepSeek Sparse Attention (https://arxiv.org/abs/2512.02556) and DeepSeek-V4's compressed-sparse hybrid at 1M context (https://arxiv.org/abs/2606.19348);
- hybrids that mix linear or recurrent layers with a few full-attention layers: Gated DeltaNet, Kimi Delta Attention (https://arxiv.org/abs/2510.26692) and Mamba-2.

Plain GQA with sliding windows remains competitive (https://sebastianraschka.com/blog/2026/open-october-llm-architecture-releases.html). Residual-stream redesign (mHC) and looped or weight-shared depth have appeared (https://sebastianraschka.com/blog/2026/notable-open-weight-models-this-week.html).

Where the field disagrees: one view holds that most gains come from data and training recipes rather than architecture; the other treats attention and state design as the main lever for long-context agents.

### 2. Durable vs moving
Durable (5+ years):
- Decoder-only transformer, next-token loss, residual stream with pre-norm (RMSNorm), SwiGLU MLPs.
- RoPE-family positional encoding. NoPE or partial-RoPE in some layers is a variation, not a replacement.
- Compute-optimal scaling logic (Chinchilla). Power-law loss curves used to plan training runs.
- MoE as the way to decouple parameter count from FLOPs per token.
- Data quality and filtering matter at least as much as size (FineWeb-style pipelines).
- Subword BPE tokenisers remain the default.

Moving (last 18 months):
- Sparse attention moved into production: DSA in V3.2 (https://arxiv.org/abs/2512.02556), adopted by GLM-5 (https://magazine.sebastianraschka.com/p/a-dream-of-spring-for-open-weight). V4 combines it with KV compression (https://arxiv.org/abs/2606.19348).
- Hybrid linear attention reached flagship scale: Qwen3-Next and Qwen3.5 use Gated DeltaNet at a 3:1 ratio, and Kimi Linear introduced KDA (https://arxiv.org/abs/2510.26692).
- Hyper-connections and mHC replace the plain residual (https://arxiv.org/abs/2512.24880).
- LatentMoE and narrower expert spaces (https://sebastianraschka.com/blog/2026/open-october-llm-architecture-releases.html).
- Multi-token prediction is used at inference for speculative decoding (Step 3.5 Flash, per Raschka above).
- Native multimodal early fusion in open models (Kimi K2.5, Qwen3.5).
- Muon-family optimisers at scale (https://arxiv.org/abs/2502.16982).
- Byte-level and tokenizer-free models are closing the gap (https://arxiv.org/abs/2609.12303).
- Data-constrained scaling laws, as high-quality text runs short (https://neurips.cc/virtual/2026/poster/149999).

### 3. Paper ladder
1. "Attention Is All You Need", Vaswani et al., 2017, NeurIPS, https://arxiv.org/abs/1706.03762. The base architecture.
2. "RoFormer: Enhanced Transformer with Rotary Position Embedding", Su et al., 2021, arXiv 2104.09864, https://arxiv.org/abs/2104.09864. The positional scheme almost all current LLMs use.
3. "Training Compute-Optimal Large Language Models" (Chinchilla), Hoffmann et al., 2022, NeurIPS, https://arxiv.org/abs/2203.15556. How to trade parameters against tokens; the base of every scaling-law discussion.
4. "Mamba: Linear-Time Sequence Modeling with Selective State Spaces", Gu & Dao, 2023, arXiv 2312.00752, https://arxiv.org/abs/2312.00752. The main non-attention backbone; hybrids descend from it.
5. "DeepSeek-V3 Technical Report", DeepSeek-AI, 2024, arXiv 2412.19437, https://arxiv.org/abs/2412.19437. The MoE, MLA and MTP recipe the 2025–26 open models copied.
6. "Gated Delta Networks: Improving Mamba2 with Delta Rule", Yang et al., 2024/ICLR 2025, https://arxiv.org/abs/2412.06464. The linear-attention layer inside Qwen3-Next and Qwen3.5.
7. "Kimi Linear: An Expressive, Efficient Attention Architecture", Kimi Team, Oct 2025, arXiv 2510.26692, https://arxiv.org/abs/2510.26692. Shows a hybrid linear/full attention design beating full attention under matched training.
8. "DeepSeek-V3.2: Pushing the Frontier of Open Large Language Models", DeepSeek-AI, Dec 2025, arXiv 2512.02556, https://arxiv.org/abs/2512.02556. Learned sparse attention (DSA) in a frontier-class open model.
9. "DeepSeek-V4: Towards Highly Efficient Million-Token Context Intelligence", DeepSeek-AI, Jun 2026, arXiv 2606.19348, https://arxiv.org/abs/2606.19348. Compressed sparse attention plus mHC. At 1M context, V4-Pro needs about 27% of V3.2's per-token FLOPs and 10% of its KV cache.

Side rungs:
- "mHC: Manifold-Constrained Hyper-Connections", DeepSeek-AI, arXiv 2512.24880, https://arxiv.org/abs/2512.24880.
- "Breaking the Token Ceiling: Distilling Smaller, Stronger Byte Models", Marathe et al., Sep 2026, arXiv 2609.12303, https://arxiv.org/abs/2609.12303.

### 4. Open problems
- At what context length and task mix does a 3:1 linear-to-full hybrid stop matching full attention on retrieval-heavy tasks such as multi-hop recall over 100k+ tokens?
- Can scaling laws for repeated or synthetic data predict the right number of epochs and the right regularisation before training? (cf. the data-constrained "SoftQ" law, https://neurips.cc/virtual/2026/poster/149999)
- Do byte-level or tokenizer-free models pay off for low-resource languages and code at small scale, not just in extrapolation? (https://arxiv.org/abs/2609.12303)
- How does MoE routing specialise, and can expert load-balancing be done without auxiliary losses at small scale?
- Do looped or weight-shared depth models trade memory for compute well enough for on-device use? (https://sebastianraschka.com/blog/2026/notable-open-weight-models-this-week.html)
- Which architectural choices actually move benchmark scores, once you control for data and post-training?

### 5. Laptop-scale reproductions
1. **Char-level GPT on Tiny Shakespeare** with nanoGPT (https://github.com/karpathy/nanoGPT). Runs in minutes on a CPU or a free Colab T4. Lesson: the whole pretraining loop (tokenise, causal attention, next-token loss, sampling) fits in a few hundred lines. Swapping learned absolute positions for RoPE shows the positional-encoding effect.
2. **Mini scaling-law sweep.** Train 5–6 tiny GPTs (0.1M–10M params) on the same data at several token budgets on a Colab T4, then fit loss against params and tokens. Lesson: power-law scaling and compute-optimal allocation appear even at toy scale. The fitted exponents are noisy, which teaches humility about extrapolation.
3. **Gated DeltaNet / hybrid attention from scratch** with Raschka's LLMs-from-scratch notebook (https://sebastianraschka.com/llms-from-scratch/ch04/08_deltanet/). Compare memory and speed against softmax attention as sequence length grows. Lesson: linear-attention layers keep a fixed-size state, which explains why hybrids win at long context and lose some exact recall.

Also cheap: train a BPE tokeniser with Karpathy's minbpe (https://github.com/karpathy/minbpe) and measure compression across languages. Lesson: tokenisation costs fall unevenly across languages.

### 6. Benchmarks and numbers
- Pretraining quality is usually reported as base-model scores on MMLU or MMLU-Pro, GSM8K or MATH, HumanEval, and long-context tests such as RULER and needle-in-a-haystack. There is no single current leaderboard for base models.
- DeepSeek-V4: Pro has 1.6T total and 49B active parameters; Flash has 284B total and 13B active; both handle 1M-token context and were trained on about 32–33T tokens. The authors estimate they trail GPT-5.4 and Gemini-3.1-Pro on reasoning by about 3–6 months (Jun 2026, https://arxiv.org/abs/2606.19348).
- Gemma 4 (2 Apr 2026, https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/):
  - Google reports the 31B dense model as #3 and the 26B MoE (3.8B active) as #6 among open models on the Arena text leaderboard.
  - Context is 128K for the edge models and 256K for the larger ones.
- Qwen3.5 has 397B total and 17B active parameters, with Gated DeltaNet hybrid attention (Feb 2026, https://magazine.sebastianraschka.com/p/a-dream-of-spring-for-open-weight).

### 7. Watch list
- Raschka's LLM Architecture Gallery and blog (https://sebastianraschka.com/llm-architecture-gallery/, https://sebastianraschka.com/notes/). The quickest structured comparison of new open-weight designs.
- Technical reports from DeepSeek, Qwen, Moonshot (Kimi), Zhipu (GLM), MiniMax, NVIDIA (Nemotron), Google (Gemma), Ai2 (OLMo), and Hugging Face (SmolLM).
- arXiv cs.CL and cs.LG; NeurIPS, ICML and ICLR; COLM.
- vLLM and Hugging Face Transformers release notes. New architectures show up there when support lands, e.g. https://vllm.ai/blog/2025-09-11-qwen3-next.

### 8. Tripwires
- A non-transformer or majority-linear backbone becomes the default for frontier pretraining. Today hybrids still keep some full-attention layers.
- Tokenizer-free byte models match BPE models at frontier scale and labs switch over.
- Pretraining on natural data stops paying, because synthetic-data or RL-only scaling dominates. That would recast the Chinchilla-centred story.

---

## 2. Post-training

### 1. State of play
The standard open recipe is a multi-stage pipeline (https://arxiv.org/abs/2512.13961):
- supervised fine-tuning on curated and largely synthetic data, including long reasoning traces;
- then preference optimisation, usually DPO or a variant;
- then reinforcement learning with verifiable rewards (RLVR), which uses programmatic checkers for maths, code and instructions.

GRPO, which needs no critic, and its fixes dominate RL for LLMs. Examples are DAPO (https://arxiv.org/abs/2503.14476) and GSPO, which uses sequence-level ratios to stabilise MoE training (https://arxiv.org/abs/2507.18071).

Distillation from stronger models is the cheapest lever. On-policy distillation, where the teacher scores the student's own samples token by token, is reported to match RL at a small fraction of the compute (https://www.thinkingmachines.ai/blog/on-policy-distillation/).

RLHF with learned reward models persists for chat style and safety. Agentic RL in tool and coding environments is the growth area (https://arxiv.org/abs/2509.02547).

The field disagrees on what RL adds. Some argue RL mainly reweights strategies the base model already has, and shrinks pass@k at large k (https://arxiv.org/abs/2504.13837, https://arxiv.org/abs/2610.04158). Others show RL compute scaling predictably with sigmoid-shaped curves (https://arxiv.org/abs/2510.13786).

### 2. Durable vs moving
Durable:
- The SFT, then preference, then RL staging (InstructGPT lineage).
- Data quality and diversity in SFT matter more than quantity.
- KL-regularised policy optimisation against a reference model.
- Preference learning from pairwise comparisons (Bradley-Terry). DPO's closed-form reparameterisation.
- Reward hacking and over-optimisation as the central failure mode.
- Distillation as the way capabilities reach small models.

Moving (last 18 months):
- RLVR at scale, with GRPO as default (https://arxiv.org/abs/2501.12948).
- Many GRPO fixes: clip-higher, dynamic sampling and token-level loss in DAPO; sequence-level importance ratios in GSPO.
- Predictive RL-compute scaling curves (https://arxiv.org/abs/2510.13786).
- On-policy distillation as a cheap alternative to RL (https://www.thinkingmachines.ai/blog/on-policy-distillation/).
- RL beyond maths to code, chat and instruction following (Olmo 3, https://arxiv.org/abs/2512.13961).
- Agentic and multi-turn RL environments (https://arxiv.org/abs/2509.02547).
- A unifying framing of post-training as off-policy vs on-policy learning (https://arxiv.org/abs/2604.07941).

### 3. Paper ladder
1. "Training language models to follow instructions with human feedback" (InstructGPT), Ouyang et al., 2022, NeurIPS, https://arxiv.org/abs/2203.02155. The canonical RLHF pipeline.
2. "Direct Preference Optimization: Your Language Model is Secretly a Reward Model", Rafailov et al., 2023, NeurIPS, https://arxiv.org/abs/2305.18290. Removes the explicit reward model and RL loop; still a default stage.
3. "DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models", Shao et al., 2024, arXiv 2402.03300, https://arxiv.org/abs/2402.03300. Introduces GRPO.
4. "Tulu 3: Pushing Frontiers in Open Language Model Post-Training", Lambert et al., 2024, arXiv 2411.15124, https://arxiv.org/abs/2411.15124. A fully open recipe that coined RLVR.
5. "DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning", DeepSeek-AI (Guo et al.), 2025, arXiv 2501.12948; published in Nature 2025 (https://www.nature.com/articles/s41586-025-09422-z), https://arxiv.org/abs/2501.12948. Pure-RL reasoning (R1-Zero) plus distillation into small models.
6. "DAPO: An Open-Source LLM Reinforcement Learning System at Scale", Yu et al., 2025, NeurIPS 2025, https://arxiv.org/abs/2503.14476. The practical fixes that make GRPO-style training stable.
7. "Does Reinforcement Learning Really Incentivize Reasoning Capacity in LLMs Beyond the Base Model?", Yue et al., 2025, NeurIPS 2025 oral, https://arxiv.org/abs/2504.13837. The pass@k critique; essential counterweight.
8. "The Art of Scaling Reinforcement Learning Compute for LLMs" (ScaleRL), Khatri et al., Oct 2025, ICLR 2026 oral (https://iclr.cc/virtual/2026/oral/10010608), https://arxiv.org/abs/2510.13786. Fits sigmoid RL-compute curves and a recipe that extrapolates.
9. "On-Policy Distillation", Lu et al. (Thinking Machines blog), Oct 2025, https://www.thinkingmachines.ai/blog/on-policy-distillation/. Dense per-token teacher signal on student rollouts, about 10x cheaper than RL in their tests.

Further reading: "Olmo 3", Olmo Team (Ettinger et al.), 2025/26, arXiv 2512.13961, https://arxiv.org/abs/2512.13961, a fully open SFT, DPO and RLVR pipeline. "Large Language Model Post-Training: A Unified View of Off-Policy and On-Policy Learning", Zhao et al., Apr 2026, https://arxiv.org/abs/2604.07941, a survey.

### 4. Open problems
- When does RL truly expand what a model can solve, rather than sharpening pass@1? Can you measure this cleanly with pass@k on a small model? (https://arxiv.org/abs/2504.13837)
- Which verifiable reward designs (unit tests, rubrics, LLM judges) resist reward hacking in non-maths domains?
- How should RL compute be split against on-policy distillation compute when a strong teacher exists?
- Why does RL on maths transfer out of domain for some base models and hurt others? (https://arxiv.org/abs/2610.04158)
- How can credit be assigned in long multi-turn agentic episodes without dense rewards?
- Does preference optimisation (DPO) still add anything after RLVR, and for which behaviours?

### 5. Laptop-scale reproductions
1. **GRPO on GSM8K with a small model** using Unsloth's free Colab notebooks (Gemma 3 1B, Qwen3 4B, Gemma 4 E2B; https://unsloth.ai/docs/get-started/unsloth-notebooks) or TRL's GRPOTrainer (https://huggingface.co/learn/llm-course/en/chapter12/6). About an hour on a T4. Lesson: a verifiable reward alone raises accuracy and changes output format and length. You can watch reward hacking happen, e.g. format gaming.
2. **DPO vs SFT on a tiny model.** Train a 0.5–1B model with TRL's DPOTrainer on a small preference set, such as a few thousand UltraFeedback pairs, with LoRA on Colab, then compare win rates under a judge. Lesson: preference learning shifts style and refusal behaviour with very little data, and beta controls drift from the reference model.
3. **Pass@k vs pass@1 before and after RL.** Sample 64 answers per problem from a base model and its GRPO-tuned version on 100 GSM8K or MATH-500 items. Lesson: this reproduces in miniature the Yue et al. finding that RL improves pass@1 while large-k coverage may not grow (https://arxiv.org/abs/2504.13837).

### 6. Benchmarks and numbers
Post-training is judged on downstream benchmarks: AIME, MATH-500, GPQA, LiveCodeBench, IFEval or IFBench, Arena and AlpacaEval (see section 5).

Concrete reference points:
- Qwen3 used on-policy distillation to reach a higher AIME'24 score than RL in about 1,800 GPU hours against 17,920 (as cited by Thinking Machines, Oct 2025, https://www.thinkingmachines.ai/blog/on-policy-distillation/).
- Olmo 3.1 Think 32B came from extending RL by about 21 days on 224 GPUs (https://arxiv.org/abs/2512.13961).

### 7. Watch list
- Ai2 (Tulu and Olmo reports, https://allenai.org/blog/olmo3).
- Thinking Machines "Connectionism" blog.
- Qwen and DeepSeek technical reports.
- Nathan Lambert's Interconnects newsletter and RLHF book (https://rlhfbook.com).
- Releases of the TRL, verl, OpenRLHF and Unsloth libraries.
- NeurIPS, ICLR and ICML. arXiv cs.LG and cs.CL.

### 8. Tripwires
- Clear evidence that RL at scale creates abilities absent from the base model at any k. That would resolve the "sharpening vs discovery" debate.
- Reward models or verifiers that generalise without hacking in open-ended domains, making RLVR-style training work for writing, research or negotiation.
- Post-training compute routinely exceeds pretraining compute for frontier models, making "post-training" the main training phase.

---

## 3. Reasoning models and test-time compute

### 1. State of play
Every frontier lab now ships "thinking" models. These are trained with RL to produce long chains of thought before answering, and users can often set the effort level. The approach descends from o1 and DeepSeek-R1 (https://arxiv.org/abs/2501.12948).

Test-time compute is spent in three ways (survey: https://aclanthology.org/2026.cl-3.10/):
- sequentially, with longer chains and self-correction;
- in parallel, by sampling many answers and aggregating them, with modes such as Gemini Deep Think. Models trained to think in parallel natively are newer (https://arxiv.org/abs/2509.04475, https://arxiv.org/abs/2512.07461);
- by verification, using learned verifiers, unit tests or formal checkers.

In July 2025 an advanced Gemini Deep Think reached officially graded IMO gold-medal level in natural language. OpenAI reported a similar result (https://deepmind.google/discover/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/). An open model with self-verification followed (https://arxiv.org/abs/2511.22570).

The field disagrees on two points:
- whether visible CoT is faithful and worth preserving for oversight (https://arxiv.org/abs/2507.11473), or should give way to latent reasoning for efficiency;
- how much of "reasoning" is new search rather than retrieval of patterns already in the base model.

### 2. Durable vs moving
Durable:
- Intermediate reasoning tokens improve multi-step accuracy (CoT).
- Majority voting and self-consistency are strong, cheap baselines.
- Verification is easier than generation, and best-of-N with a good verifier scales.
- Process supervision vs outcome supervision as a design axis.
- Compute-optimal allocation: for hard prompts, spending test-time compute can beat spending on a larger model (Snell et al. 2024).
- Accuracy rises roughly log-linearly with thinking tokens.

Moving (last 18 months):
- RL-trained long CoT is the default rather than prompted CoT (https://arxiv.org/abs/2501.12948).
- Very cheap reasoning distillation and budget forcing (s1: 1k examples; https://arxiv.org/abs/2501.19393).
- Natural-language proofs at IMO gold level, with self-verification (https://arxiv.org/abs/2511.22570).
- Native parallel thinking (https://arxiv.org/abs/2509.04475, https://arxiv.org/abs/2512.07461).
- Adaptive effort controls and work on "overthinking".
- CoT monitorability as a safety property (https://arxiv.org/abs/2507.11473, https://arxiv.org/abs/2503.11926).
- Looped or latent-depth models that reason without tokens (https://arxiv.org/abs/2610.02741).

### 3. Paper ladder
1. "Chain-of-Thought Prompting Elicits Reasoning in Large Language Models", Wei et al., 2022, NeurIPS, https://arxiv.org/abs/2201.11903. The founding observation.
2. "Self-Consistency Improves Chain of Thought Reasoning in Language Models", Wang et al., 2022/ICLR 2023, https://arxiv.org/abs/2203.11171. Parallel sampling plus voting; still the baseline to beat.
3. "Let's Verify Step by Step", Lightman et al., 2023, arXiv 2305.20050, https://arxiv.org/abs/2305.20050. Process reward models and PRM800K; verifier-guided best-of-N.
4. "Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters", Snell et al., 2024, arXiv 2408.03314, https://arxiv.org/abs/2408.03314. The framing for trading inference compute against parameters.
5. "Learning to Reason with LLMs" (o1), OpenAI blog, Sep 2024, https://openai.com/index/learning-to-reason-with-llms/. The first public train-time and test-time compute scaling curves for an RL-trained reasoner.
6. "DeepSeek-R1", DeepSeek-AI, Jan 2025, arXiv 2501.12948 / Nature 2025, https://arxiv.org/abs/2501.12948. An open recipe; emergent long CoT from outcome-reward RL.
7. "s1: Simple test-time scaling", Muennighoff et al., Jan 2025, EMNLP 2025 (https://aclanthology.org/2025.emnlp-main.1025), https://arxiv.org/abs/2501.19393. 1k curated traces plus "budget forcing". A minimal, reproducible test-time scaling result.
8. "Chain of Thought Monitorability: A New and Fragile Opportunity for AI Safety", Korbak et al., Jul 2025, arXiv 2507.11473, https://arxiv.org/abs/2507.11473. Why the legibility of reasoning traces matters and how training pressure could erode it.
9. "DeepSeekMath-V2: Towards Self-Verifiable Mathematical Reasoning", DeepSeek-AI, Nov 2025, arXiv 2511.22570, https://arxiv.org/abs/2511.22570. Generator–verifier training for natural-language proofs. Gold-level IMO 2025 and 118/120 on Putnam 2024 with scaled test-time compute (https://huggingface.co/deepseek-ai/DeepSeek-Math-V2).

Further reading: "ParaThinker: Native Parallel Thinking as a New Paradigm to Scale LLM Test-time Compute", 2025, https://arxiv.org/abs/2509.04475. "A Survey of Test-time Compute: From Intuitive Inference to Deliberate Reasoning", Ji et al., Computational Linguistics 52(3), 2026, https://aclanthology.org/2026.cl-3.10/.

### 4. Open problems
- How should a model decide how long to think per problem, without overthinking easy items or quitting early on hard ones?
- When does parallel sampling with a verifier beat one long chain at equal token cost, and how does the answer depend on model size?
- How faithful is a reasoning trace to the computation that produced the answer, and can faithfulness be measured on small open models? (https://arxiv.org/abs/2507.11473)
- Can learned verifiers for proofs or code be made robust enough to serve as RL rewards without being gamed? (https://arxiv.org/abs/2511.22570)
- Do latent or looped reasoning methods keep the monitorability of text CoT? (https://arxiv.org/abs/2610.02741)

### 5. Laptop-scale reproductions
1. **Self-consistency curve.** With a 0.5–2B instruct model (e.g. Qwen3 or Qwen3.5 small, Gemma 4 E2B) in Ollama or llama.cpp on a laptop, or vLLM on a Colab T4, sample N = 1…32 answers on 100 GSM8K items. Plot majority-vote and pass@N accuracy against N. Lesson: test-time compute helps log-linearly, and the gap between pass@N and majority vote is the value a perfect verifier could unlock.
2. **Budget forcing à la s1.** Use a small open reasoning model, e.g. a distilled R1 or Qwen3 1.7B in thinking mode. Cap or extend its thinking by truncating the trace or appending "Wait" (https://github.com/simplescaling/s1), then measure accuracy against thinking tokens on MATH-500 subsets. Lesson: thinking length is a controllable knob, with diminishing returns and occasional harm.
3. **Verifier-guided best-of-N for code.** Generate N solutions to HumanEval or MBPP problems with a small model and select by running the unit tests. Compare with random selection. Lesson: verification is cheaper than generation, and an oracle verifier turns sampling into accuracy. It also shows why RLVR works.

### 6. Benchmarks and numbers
Reasoning is evaluated on AIME 2025/2026, HMMT, GPQA-Diamond, Humanity's Last Exam, FrontierMath, ARC-AGI-2, LiveCodeBench and Codeforces ratings. Current numbers are in section 5.6.

Milestones:
- IMO 2025: Gemini Deep Think scored 35/42, gold-medal standard, officially graded (21 Jul 2025, https://deepmind.google/discover/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/).
- DeepSeekMath-V2 (open weights): gold-level IMO 2025 and 118/120 on Putnam 2024 (Nov 2025, https://huggingface.co/deepseek-ai/DeepSeek-Math-V2).

### 7. Watch list
- OpenAI, Google DeepMind and Anthropic model cards and system cards. These report thinking-effort scaling.
- DeepSeek and Qwen technical reports.
- MathArena (https://matharena.ai) for fresh competitions without contamination.
- Epoch AI Benchmarking Hub (https://epoch.ai/benchmarks).
- ARC Prize (https://arcprize.org).
- NeurIPS, ICLR and ICML; the MATH-AI and reasoning workshops.
- Alignment Forum and AISI publications on CoT monitoring.

### 8. Tripwires
- Frontier labs move to latent, non-text reasoning, so that CoT is no longer readable. That would change both the method and the safety chapters.
- Test-time compute returns flatten, with no gains past some budget across tasks, or a cheap method makes long CoT unnecessary.
- AI systems routinely produce verified, novel research-level proofs, e.g. solving open problems with formal checks. Reasoning would then move from benchmarks to discovery.

---

## 4. Efficiency and open-weight models

### 1. State of play
Serving is dominated by vLLM and SGLang, both open source, on datacentre GPUs. On laptops, llama.cpp/GGUF, Ollama and MLX dominate.

The core tricks are now standard:
- paged KV cache and continuous batching;
- FlashAttention kernels;
- weight quantisation: 4-bit GGUF, AWQ or GPTQ for local use; FP8 and, increasingly, NVFP4 in datacentres. NVIDIA reported full 4-bit pretraining of a 12B model on 10T tokens that matched FP8 (https://arxiv.org/abs/2509.25149);
- speculative decoding via EAGLE-3 draft heads (https://arxiv.org/abs/2503.01840) or a model's own multi-token-prediction head (https://rits.shanghai.nyu.edu/ai/qwen4-35b-a3b-open-weights-day-one-support/).

Architecture is now an efficiency lever too. MoE with about 3B active parameters, plus hybrid linear or sparse attention, makes 30B-class models usable on a 32 GB laptop.

Open weights trail the frontier by months, not years: DeepSeek's own estimate is 3–6 months (https://arxiv.org/abs/2606.19348). Chinese labs (Qwen, DeepSeek, Kimi, GLM, MiniMax) lead most open-model rankings, with strong entries from Google's Gemma (https://artificialanalysis.ai/models/open-source/small).

Pruning matters less in practice than distillation into small dense models.

### 2. Durable vs moving
Durable:
- Inference is memory-bandwidth-bound at small batch, so bytes per parameter and KV-cache size set speed.
- 4-bit weight-only quantisation loses little quality for most uses. Outlier handling matters (LLM.int8, AWQ).
- Speculative decoding is lossless, because rejection sampling preserves the target distribution.
- LoRA/QLoRA for cheap fine-tuning.
- Distillation beats pruning for making small models.
- Paged KV cache and continuous batching.

Moving (last 18 months):
- FP4 formats (NVFP4, MXFP4) for inference and even pretraining (https://arxiv.org/abs/2509.25149, https://developers.redhat.com/articles/2026/02/04/accelerating-large-language-models-nvfp4-quantization).
- MTP heads shipped as built-in drafters (Qwen4, https://rits.shanghai.nyu.edu/ai/qwen4-35b-a3b-open-weights-day-one-support/). EAGLE-3 is mainstream in vLLM and SGLang (https://vllm.ai/blog/2026-07-13-eagle-3-amd-instinct, https://lmsys.org/blog/2026-08-04-specforge-v0-3).
- KV-cache reduction by architecture rather than by serving tricks (MLA, sparse or compressed attention, hybrids; https://arxiv.org/abs/2606.19348).
- Small-model quality has risen sharply. For example, Qwen3.5-9B leads models under 10B and runs in about 6 GB at 4-bit (https://artificialanalysis.ai/articles/qwen3-5-small-models).
- Small models are natively multimodal (Gemma 4, Qwen3.5).
- Looped or weight-shared small models trade compute for memory (https://sebastianraschka.com/blog/2026/notable-open-weight-models-this-week.html).

### 3. Paper ladder
1. "FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness", Dao et al., 2022, NeurIPS, https://arxiv.org/abs/2205.14135. IO-aware kernels; teaches the memory hierarchy view.
2. "Fast Inference from Transformers via Speculative Decoding", Leviathan et al., 2022/ICML 2023, https://arxiv.org/abs/2211.17192. Lossless draft-and-verify decoding.
3. "GPTQ: Accurate Post-Training Quantization for Generative Pre-trained Transformers", Frantar et al., 2022/ICLR 2023, https://arxiv.org/abs/2210.17323. One-shot 3–4-bit weight quantisation.
4. "QLoRA: Efficient Finetuning of Quantized LLMs", Dettmers et al., 2023, NeurIPS, https://arxiv.org/abs/2305.14314. 4-bit NF4 base plus LoRA; why fine-tuning on Colab works.
5. "Efficient Memory Management for Large Language Model Serving with PagedAttention" (vLLM), Kwon et al., 2023, SOSP, https://arxiv.org/abs/2309.06180. The serving architecture everything builds on.
6. "AWQ: Activation-aware Weight Quantization for LLM Compression and Acceleration", Lin et al., 2023/MLSys 2024, https://arxiv.org/abs/2306.00978. Protecting salient channels; widely used for 4-bit deployment.
7. "EAGLE-3: Scaling up Inference Acceleration of Large Language Models via Training-Time Test", Li et al., Mar 2025, NeurIPS 2025 (https://neurips.cc/virtual/2025/poster/119930), https://arxiv.org/abs/2503.01840. The current standard drafter design in production stacks.
8. "Pretraining Large Language Models with NVFP4", NVIDIA (Abecassis et al.), Sep 2025, arXiv 2509.25149, https://arxiv.org/abs/2509.25149. A 4-bit training run of 12B params on 10T tokens, comparable to FP8.
9. "DeepSeek-V4: Towards Highly Efficient Million-Token Context Intelligence", DeepSeek-AI, Jun 2026, https://arxiv.org/abs/2606.19348. Efficiency through architecture: 10% of V3.2's KV cache at 1M context.

Further reading: SparseGPT (Frantar & Alistarh, 2023, https://arxiv.org/abs/2301.00774) for one-shot pruning.

### 4. Open problems
- How much do 4-bit and lower quantisation hurt long-CoT reasoning and agentic tool use, compared with short-answer benchmarks? Reasoning errors may compound.
- Can the KV cache be compressed or evicted at inference without retraining, and still keep long-context recall?
- What draft-acceptance rate does speculative decoding reach on reasoning traces compared with chat, and how should draft length adapt?
- For a fixed laptop memory budget, which wins: a 30B MoE at 3-bit, or a 9B dense model at 8-bit?
- Can pruning plus short distillation match training a small model from scratch at the 1–4B scale?

### 5. Laptop-scale reproductions
1. **Quantisation sweep.** Download one small model (Qwen3.5-2B or 4B, or Gemma 4 E2B) as GGUF at Q8_0, Q6_K, Q4_K_M and Q3_K / Q2_K. Measure perplexity with `llama-perplexity` on wikitext, tokens/s and RAM on a laptop CPU or Apple Silicon. Lesson: quality stays almost flat to 4 bits and then falls off a cliff, and speed tracks bytes moved.
2. **Speculative decoding by hand.** In Hugging Face Transformers on a Colab T4, use assisted generation with a small draft model, e.g. Qwen3.5-0.8B drafting for Qwen3.5-4B (same tokenizer). Compare throughput and confirm identical greedy outputs. Lesson: draft-and-verify is lossless, and the speed-up depends on the acceptance rate.
3. **QLoRA fine-tune on free Colab.** Run an Unsloth or TRL QLoRA SFT of a 1–4B model (https://unsloth.ai/docs/get-started/unsloth-notebooks) on a small task dataset, export to GGUF and run it in Ollama or llama.cpp. Lesson: the full open-weight workflow (adapt, quantise, serve locally) fits on free hardware.

**Best current small or open options for hands-on teaching (Dec 2026)**
- **Qwen3.5 0.8B / 2B / 4B / 9B** (Mar 2026, Apache 2.0). Multimodal. At 4-bit they need under 2 GB (0.8B, 2B), about 3 GB (4B) and about 6 GB (9B). The 9B was the top model under 10B on Artificial Analysis at release (https://artificialanalysis.ai/articles/qwen3-5-small-models). They have free Unsloth Colab SFT and GRPO notebooks.
- **Gemma 4 E2B / E4B** (Apr 2026, Apache 2.0). Run offline on phones or a Raspberry Pi, with 128K context (https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/). There is a free Unsloth GRPO notebook for E2B (https://unsloth.ai/docs/get-started/unsloth-notebooks). Gemma 4 26B-A4B and 31B suit 32 GB+ machines.
- **Qwen4-35B-A3B** (3 Dec 2026, Apache 2.0). A Gated DeltaNet plus sparse-attention MoE with 1M context. GGUF and MLX builds were available on day one. About 57B stored parameters, so it needs a 32–64 GB machine (https://rits.shanghai.nyu.edu/ai/qwen4-35b-a3b-open-weights-day-one-support/). Good for showing modern architecture on a high-end laptop.
- **Tiny-model leaders (≤4B)** on Artificial Analysis's Progress Index (Dec 2026): K2 Horizon 3.7B, LFM3-1.7B (Liquid AI), MiniCPM5-2B, and Granite 4.2 3B (https://artificialanalysis.ai/models/open-source/tiny). Check each licence: LFM-family licences have historically not been plain Apache [unverified for LFM3]. MiniCPM5-15B-A2.5B scores highest of any open model under 4B active (2 Dec 2026, https://artificialanalysis.ai/articles/openbmb-s-minicpm5-15b-a2-5b-scores-the-highest-of-any-open-weights-model-under-4b-active-parameters).
- **Fully open for teaching data and training transparency:** Olmo 3 7B Think/Instruct, which releases data, code and checkpoints (https://huggingface.co/allenai/Olmo-3-7B-Think, https://arxiv.org/abs/2512.13961).
- **Runtimes:** Ollama and llama.cpp (CPU, any OS); MLX (Apple Silicon); vLLM on a Colab T4 or L4 for serving labs; Unsloth or TRL for fine-tuning.

### 6. Benchmarks and numbers
- Artificial Analysis Intelligence Index for Qwen3.5 small models (5 Mar 2026): 9B scores 32, 4B 27, 2B 16, 0.8B 9 (https://artificialanalysis.ai/articles/qwen3-5-small-models). Note that AA's index has since been revised. By 2 Dec 2026, MiniCPM5-15B-A2.5B scored 11 on the current version, so scores across versions are not comparable (https://artificialanalysis.ai/articles/openbmb-s-minicpm5-15b-a2-5b-scores-the-highest-of-any-open-weights-model-under-4b-active-parameters).
- Small open models (4B–40B), top of AA's Progress Index v1 (Dec 2026): Qwen4 35B A3B and Thinking Machines' Inkling 2 Mini (26B, 5.4B active) are tied at 300 (https://artificialanalysis.ai/models/open-source/small).
- Speculative decoding: Qwen4's built-in MTP drafter gave about a 22% generation speed-up with three draft tokens at 4-bit on an Apple M5, per Hugging Face measurement (Dec 2026, https://rits.shanghai.nyu.edu/ai/qwen4-35b-a3b-open-weights-day-one-support/).
- NVFP4: 12B model trained on 10T tokens, with loss and accuracy comparable to FP8 (Sep 2025, https://arxiv.org/abs/2509.25149).
- Standard serving metrics are tokens/s, time-to-first-token and inter-token latency; there is no single canonical leaderboard. Artificial Analysis also publishes provider speed and price comparisons.

### 7. Watch list
- Artificial Analysis open-weights pages (https://artificialanalysis.ai/models/open-source/tiny, …/small).
- Hugging Face trending models and the Open LLM community.
- r/LocalLLaMA.
- Raschka's architecture blog.
- vLLM blog (https://vllm.ai/blog) and LMSYS/SGLang blog (https://lmsys.org/blog).
- llama.cpp and Ollama releases.
- Unsloth docs.
- MLSys, OSDI and SOSP; NeurIPS and ICLR efficiency tracks.

### 8. Tripwires
- Open-weight models reach parity with the closed frontier at release, removing the months-long lag.
- Sub-4-bit (e.g. ternary or 2-bit) training or inference becomes lossless and standard, changing the hardware story.
- A sub-4B model that runs on a phone becomes good enough for most agentic coding or analysis tasks, making local-first the default deployment.

---

## 5. LLM evaluation

### 1. State of play
Benchmarks now saturate within months, and the field relies on four kinds of measurement:
- **hard expert sets:** Humanity's Last Exam, FrontierMath, GPQA;
- **agentic task suites with long horizons:** SWE-bench Pro, OSWorld, METR's time-horizon suites;
- **interactive novel-task tests:** ARC-AGI-3;
- **human-preference arenas.**

Aggregate indices are now common: Epoch Capabilities Index (https://epoch.ai/benchmarks), Artificial Analysis Intelligence Index, and METR's time horizon.

Benchmark validity is the central problem:
- Epoch flagged 46% of a sampled set of HLE questions as substantially flawed (https://epoch.ai/benchmarks/hle/review).
- FrontierMath v2 fixed errors affecting 42% of problems (https://epoch.ai/benchmarks/frontiermath-tier-4-v2).
- OpenAI stopped reporting SWE-bench Verified because of contamination and broken tests (https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/).

LLM-as-judge is everywhere but measurably biased (https://arxiv.org/abs/2606.19544). Arena-style rankings face critiques over private testing and sampling (https://arxiv.org/abs/2504.20879).

There are two neutral positions:
- **Aggregate trend lines** such as METR's are the best forecast signal (https://metr.org/blog/2026-11-20-q4-2026-capability-update/).
- **Task-specific, held-out, real-world evals** are the only trustworthy measure.

### 2. Durable vs moving
Durable:
- Held-out test sets; train/test contamination as a primary threat.
- Goodhart's law: optimising a benchmark erodes its meaning.
- Report variance and confidence intervals; pass@k vs pass@1.
- Human preference as ground truth for open-ended quality, with its own biases.
- Holistic, multi-metric reporting (HELM).
- Judge biases: position, verbosity, self-preference.

Moving (last 18 months):
- Benchmark lifetimes shrank. TH1.1 was saturated within about a year (https://metr.org/blog/2026-11-20-q4-2026-capability-update/). ARC-AGI-3 went from frontier scores near zero at launch (Mar 2026, https://arxiv.org/abs/2603.24621) to about 99.9% with a provider harness by Sep 2026 (https://arcprize.org/blog/astra).
- Harness and scaffold now materially change scores, so leaderboards label the condition (https://arcprize.org/blog/astra).
- Benchmark-quality audits became routine (https://epoch.ai/benchmarks/hle/review).
- Contamination-resistant replacements: SWE-bench Pro (https://scale.com/blog/swe-bench-pro) and MathArena-style fresh competitions.
- Time horizon emerged as a headline capability metric (https://metr.org/time-horizons/).
- Reward hacking during evaluations is now scored and reported (METR, above).

### 3. Paper ladder
1. "Measuring Massive Multitask Language Understanding" (MMLU), Hendrycks et al., 2020/ICLR 2021, https://arxiv.org/abs/2009.03300. The archetypal knowledge benchmark and the archetypal saturation story.
2. "Holistic Evaluation of Language Models" (HELM), Liang et al., 2022, TMLR, https://arxiv.org/abs/2211.09110. Multi-metric, scenario-based evaluation.
3. "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena", Zheng et al., 2023, NeurIPS D&B, https://arxiv.org/abs/2306.05685. Founded LLM-as-judge and Arena; catalogued judge biases.
4. "SWE-bench: Can Language Models Resolve Real-World GitHub Issues?", Jimenez et al., 2023/ICLR 2024, https://arxiv.org/abs/2310.06770. The shift to execution-checked agentic tasks.
5. "Humanity's Last Exam", Phan et al., Jan 2025, arXiv 2501.14249, https://arxiv.org/abs/2501.14249. A frontier expert-question set. Read it alongside Epoch's 2026 audit (https://epoch.ai/benchmarks/hle/review).
6. "Measuring AI Ability to Complete Long Tasks", Kwa et al. (METR), Mar 2025, arXiv 2503.14499, https://arxiv.org/abs/2503.14499. The 50% time-horizon metric and its doubling trend.
7. "The Leaderboard Illusion", Singh et al., Apr 2025, NeurIPS 2025, https://arxiv.org/abs/2504.20879. How private testing and sampling distort Arena rankings.
8. "Reliability without Validity: A Systematic, Large-Scale Evaluation of LLM-as-a-Judge Models Across Agreement, Consistency, and Bias", Norman et al., Jun 2026, arXiv 2606.19544, https://arxiv.org/abs/2606.19544. Exact-match agreement overstates judge quality by 33–41 points compared with kappa. High test-retest reliability coexists with strong position bias.
9. "Why we no longer evaluate SWE-bench Verified", OpenAI, Feb 2026, https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/. A primary write-up of contamination and flawed tests retiring a flagship benchmark.

Further reading: ARC-AGI-3 technical paper, ARC Prize Foundation, Mar 2026, https://arxiv.org/abs/2603.24621 (author list [unverified]). METR Q4 2026 capability update (https://metr.org/blog/2026-11-20-q4-2026-capability-update/).

### 4. Open problems
- How can a benchmark be built that stays uncontaminated and unsaturated for more than a year? Options include dynamic generation, private holdouts and fresh competitions.
- How much of a reported score comes from harness, prompt and tool settings rather than the model? Can that share be measured on small open models? (https://arcprize.org/blog/astra)
- When can an LLM judge stand in for human raters, and how should position and self-preference bias be corrected? (https://arxiv.org/abs/2606.19544)
- How can label errors in a benchmark be found automatically, and how do they change model rankings? (https://epoch.ai/benchmarks/hle/review)
- Do time-horizon trends hold outside software tasks, and how sensitive are they to the human-baseline method? (https://metr.org/blog/2026-11-20-q4-2026-capability-update/)

### 5. Laptop-scale reproductions
1. **Contamination probe.** Prompt a small open model (Qwen3.5-2B or Olmo 3 7B) with the first half of GSM8K or MMLU test items, and of freshly written items in the same style. Compare exact-continuation rates and accuracy. Olmo's open training data lets you check membership directly. Lesson: memorisation inflates scores, and new items are the control.
2. **LLM-as-judge bias test.** Use a free API tier or a local 4–9B model as judge on 100 answer pairs from MT-Bench. Swap the A/B order and measure flip rate, and compare against human labels with Cohen's kappa rather than raw agreement. Lesson: this reproduces in miniature the position-bias and agreement-inflation findings (https://arxiv.org/abs/2606.19544).
3. **Prompt and harness sensitivity.** Evaluate one small model on a 200-item MMLU-Pro or GSM8K subset with lm-evaluation-harness (https://github.com/EleutherAI/lm-evaluation-harness) under 3–4 prompt formats (zero-shot vs few-shot, CoT vs none, answer parsing). Report bootstrap CIs. Lesson: formatting choices can move scores more than model differences, so always report CIs and settings.

### 6. Benchmarks and numbers
Sources shown were current to early December 2026. Model names are as given by the sources.

- **ARC-AGI-3:**
  - Sep 2026: GPT-6 Astra scored 62.7% with the standard harness ($26K) and 99.9% with the Provider Adapter harness, about $19K (https://arcprize.org/blog/astra).
  - Nov 2026: the leaderboard lists GPT-6.2 at 100.00% (https://arcprize.org/results).
- **ARC-AGI-2:** GPT-6.2 at 95.8% (17 Nov 2026, https://arcprize.org/results).
- **Humanity's Last Exam:** Claude Fable 5.2 (max) at 74.3% on Artificial Analysis (accessed Dec 2026, https://artificialanalysis.ai/evaluations/humanitys-last-exam). Epoch judges HLE "Flawed": 22 of 48 sampled items had substantial errors (Aug 2026, https://epoch.ai/benchmarks/hle/review).
- **Epoch Capabilities Index:** the top score of 173 belongs to Claude Fable 5.2, from pre-launch testing (page updated 8 Dec 2026, https://epoch.ai/benchmarks).
- **FrontierMath:** v2 released 12 Jun 2026 after fixes affecting 42% of problems. 338 problems, 43 of them in Tier 4 (https://epoch.ai/benchmarks/frontiermath-tier-4-v2). Current top scores were not confirmed.
- **METR time horizon (20 Nov 2026):**
  - Frontier models reach up to about 27 hours (50% horizon) on TH2's verifiable subset.
  - The combined trend doubles about every 3.6 months (95% CI 2.1–4.9).
  - The TH1.1 suite was saturated (https://metr.org/blog/2026-11-20-q4-2026-capability-update/).
- **SWE-bench:**
  - Verified: the state of the art moved only from 74.9% to 80.9% in six months, and OpenAI retired it (23 Feb 2026, https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/).
  - SWE-bench Pro public: the top listed is Muse Spark 1.1 at 61.5 ± 3.1. The page is undated and may lag newer models (https://labs.scale.com/leaderboard/swe_bench_pro_public).
- **Arena:** per the AI Index 2026, the top closed model scored 1,503 against 1,454 for the top open model (https://hai.stanford.edu/ai-index/2026-ai-index-report/technical-performance).

### 7. Watch list
- Epoch AI Benchmarking Hub and benchmark reviews (https://epoch.ai/benchmarks).
- METR (https://metr.org/time-horizons/).
- ARC Prize (https://arcprize.org/results).
- Artificial Analysis (https://artificialanalysis.ai).
- Scale Labs leaderboards.
- LMArena (https://lmarena.ai).
- MathArena.
- Stanford AI Index (annual).
- UK AISI and US CAISI evaluation reports.
- NeurIPS Datasets & Benchmarks track.
- Model system cards.

### 8. Tripwires
- A durable, contamination-proof evaluation paradigm becomes standard, e.g. continuously generated or private tasks with audited labels. That would replace static benchmark tables.
- Time-horizon trends break, either flattening or jumping by an order of magnitude. That would recast capability forecasting.
- LLM judges are shown valid enough to replace human raters for open-ended quality, or are shown systematically invalid. Either result would reset how post-training and evals are run.

---

## Biggest changes since mid-2025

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
