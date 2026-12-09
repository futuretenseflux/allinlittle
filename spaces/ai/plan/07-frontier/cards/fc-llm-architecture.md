---
id: fc-llm-architecture
title: LLM architectures and pretraining
as_of: '2026-12-09'
review_by: '2027-03-09'
volatility: fast
feeds_units:
- U38
feeds_ascents:
- A01
source: evidence/research/frontier_llm_core.md
---

# LLM architectures and pretraining

As of 9 December 2026. Review by 9 March 2027. Statements about 2025 or later carry a URL; anything marked [unverified] may not be used to fill a slot.

## State of play
Frontier and open-weight LLMs are still decoder-only transformers trained on next-token prediction. Large models are almost all sparse mixture-of-experts (MoE) with few active parameters, e.g. Qwen3.5 at 397B total and 17B active, and GLM-5 at 744B total and 40B active (https://magazine.sebastianraschka.com/p/a-dream-of-spring-for-open-weight). Most innovation now targets attention cost at long context:
- compressed KV (MLA);
- learned sparse selection: DeepSeek Sparse Attention (https://arxiv.org/abs/2512.02556) and DeepSeek-V4's compressed-sparse hybrid at 1M context (https://arxiv.org/abs/2606.19348);
- hybrids that mix linear or recurrent layers with a few full-attention layers: Gated DeltaNet, Kimi Delta Attention (https://arxiv.org/abs/2510.26692) and Mamba-2.

Plain GQA with sliding windows remains competitive (https://sebastianraschka.com/blog/2026/open-october-llm-architecture-releases.html). Residual-stream redesign (mHC) and looped or weight-shared depth have appeared (https://sebastianraschka.com/blog/2026/notable-open-weight-models-this-week.html).

Where the field disagrees: one view holds that most gains come from data and training recipes rather than architecture; the other treats attention and state design as the main lever for long-context agents.

## Durable vs moving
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

## Paper ladder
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

## Open problems
- At what context length and task mix does a 3:1 linear-to-full hybrid stop matching full attention on retrieval-heavy tasks such as multi-hop recall over 100k+ tokens?
- Can scaling laws for repeated or synthetic data predict the right number of epochs and the right regularisation before training? (cf. the data-constrained "SoftQ" law, https://neurips.cc/virtual/2026/poster/149999)
- Do byte-level or tokenizer-free models pay off for low-resource languages and code at small scale, not just in extrapolation? (https://arxiv.org/abs/2609.12303)
- How does MoE routing specialise, and can expert load-balancing be done without auxiliary losses at small scale?
- Do looped or weight-shared depth models trade memory for compute well enough for on-device use? (https://sebastianraschka.com/blog/2026/notable-open-weight-models-this-week.html)
- Which architectural choices actually move benchmark scores, once you control for data and post-training?

## Laptop-scale reproductions
1. **Char-level GPT on Tiny Shakespeare** with nanoGPT (https://github.com/karpathy/nanoGPT). Runs in minutes on a CPU or a free Colab T4. Lesson: the whole pretraining loop (tokenise, causal attention, next-token loss, sampling) fits in a few hundred lines. Swapping learned absolute positions for RoPE shows the positional-encoding effect.
2. **Mini scaling-law sweep.** Train 5–6 tiny GPTs (0.1M–10M params) on the same data at several token budgets on a Colab T4, then fit loss against params and tokens. Lesson: power-law scaling and compute-optimal allocation appear even at toy scale. The fitted exponents are noisy, which teaches humility about extrapolation.
3. **Gated DeltaNet / hybrid attention from scratch** with Raschka's LLMs-from-scratch notebook (https://sebastianraschka.com/llms-from-scratch/ch04/08_deltanet/). Compare memory and speed against softmax attention as sequence length grows. Lesson: linear-attention layers keep a fixed-size state, which explains why hybrids win at long context and lose some exact recall.

Also cheap: train a BPE tokeniser with Karpathy's minbpe (https://github.com/karpathy/minbpe) and measure compression across languages. Lesson: tokenisation costs fall unevenly across languages.

## Benchmarks and numbers
- Pretraining quality is usually reported as base-model scores on MMLU or MMLU-Pro, GSM8K or MATH, HumanEval, and long-context tests such as RULER and needle-in-a-haystack. There is no single current leaderboard for base models.
- DeepSeek-V4: Pro has 1.6T total and 49B active parameters; Flash has 284B total and 13B active; both handle 1M-token context and were trained on about 32–33T tokens. The authors estimate they trail GPT-5.4 and Gemini-3.1-Pro on reasoning by about 3–6 months (Jun 2026, https://arxiv.org/abs/2606.19348).
- Gemma 4 (2 Apr 2026, https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/):
  - Google reports the 31B dense model as #3 and the 26B MoE (3.8B active) as #6 among open models on the Arena text leaderboard.
  - Context is 128K for the edge models and 256K for the larger ones.
- Qwen3.5 has 397B total and 17B active parameters, with Gated DeltaNet hybrid attention (Feb 2026, https://magazine.sebastianraschka.com/p/a-dream-of-spring-for-open-weight).

## Watch list
- Raschka's LLM Architecture Gallery and blog (https://sebastianraschka.com/llm-architecture-gallery/, https://sebastianraschka.com/notes/). The quickest structured comparison of new open-weight designs.
- Technical reports from DeepSeek, Qwen, Moonshot (Kimi), Zhipu (GLM), MiniMax, NVIDIA (Nemotron), Google (Gemma), Ai2 (OLMo), and Hugging Face (SmolLM).
- arXiv cs.CL and cs.LG; NeurIPS, ICML and ICLR; COLM.
- vLLM and Hugging Face Transformers release notes. New architectures show up there when support lands, e.g. https://vllm.ai/blog/2025-09-11-qwen3-next.

## Tripwires
- A non-transformer or majority-linear backbone becomes the default for frontier pretraining. Today hybrids still keep some full-attention layers.
- Tokenizer-free byte models match BPE models at frontier scale and labs switch over.
- Pretraining on natural data stops paying, because synthetic-data or RL-only scaling dominates. That would recast the Chinchilla-centred story.

## Refresh queries
Run each with the current year, then visit the watch list above and this year's accepted-paper lists for the venues named there.
- "open-weight LLM architecture {year}"
- "attention variant long context {year}"
- "mixture of experts LLM {year}"
- "scaling laws language model {year}"
- "tokenizer-free byte-level language model {year}"
