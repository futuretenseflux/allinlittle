---
id: fc-llm-efficiency
title: Efficiency, open-weight and small language models
as_of: '2026-12-09'
review_by: '2027-03-09'
volatility: fast
feeds_units:
- U37
- U39
- U40
feeds_ascents:
- A13
source: evidence/research/frontier_llm_core.md
---

# Efficiency, open-weight and small language models

As of 9 December 2026. Review by 9 March 2027. Statements about 2025 or later carry a URL; anything marked [unverified] may not be used to fill a slot.

## State of play
Serving is dominated by vLLM and SGLang, both open source, on datacentre GPUs. On laptops, llama.cpp/GGUF, Ollama and MLX dominate.

The core tricks are now standard:
- paged KV cache and continuous batching;
- FlashAttention kernels;
- weight quantisation: 4-bit GGUF, AWQ or GPTQ for local use; FP8 and, increasingly, NVFP4 in datacentres. NVIDIA reported full 4-bit pretraining of a 12B model on 10T tokens that matched FP8 (https://arxiv.org/abs/2509.25149);
- speculative decoding via EAGLE-3 draft heads (https://arxiv.org/abs/2503.01840) or a model's own multi-token-prediction head (https://rits.shanghai.nyu.edu/ai/qwen4-35b-a3b-open-weights-day-one-support/).

Architecture is now an efficiency lever too. MoE with about 3B active parameters, plus hybrid linear or sparse attention, makes 30B-class models usable on a 32 GB laptop.

Open weights trail the frontier by months, not years: DeepSeek's own estimate is 3–6 months (https://arxiv.org/abs/2606.19348). Chinese labs (Qwen, DeepSeek, Kimi, GLM, MiniMax) lead most open-model rankings, with strong entries from Google's Gemma (https://artificialanalysis.ai/models/open-source/small).

Pruning matters less in practice than distillation into small dense models.

## Durable vs moving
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

## Paper ladder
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

## Open problems
- How much do 4-bit and lower quantisation hurt long-CoT reasoning and agentic tool use, compared with short-answer benchmarks? Reasoning errors may compound.
- Can the KV cache be compressed or evicted at inference without retraining, and still keep long-context recall?
- What draft-acceptance rate does speculative decoding reach on reasoning traces compared with chat, and how should draft length adapt?
- For a fixed laptop memory budget, which wins: a 30B MoE at 3-bit, or a 9B dense model at 8-bit?
- Can pruning plus short distillation match training a small model from scratch at the 1–4B scale?

## Laptop-scale reproductions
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

## Benchmarks and numbers
- Artificial Analysis Intelligence Index for Qwen3.5 small models (5 Mar 2026): 9B scores 32, 4B 27, 2B 16, 0.8B 9 (https://artificialanalysis.ai/articles/qwen3-5-small-models). Note that AA's index has since been revised. By 2 Dec 2026, MiniCPM5-15B-A2.5B scored 11 on the current version, so scores across versions are not comparable (https://artificialanalysis.ai/articles/openbmb-s-minicpm5-15b-a2-5b-scores-the-highest-of-any-open-weights-model-under-4b-active-parameters).
- Small open models (4B–40B), top of AA's Progress Index v1 (Dec 2026): Qwen4 35B A3B and Thinking Machines' Inkling 2 Mini (26B, 5.4B active) are tied at 300 (https://artificialanalysis.ai/models/open-source/small).
- Speculative decoding: Qwen4's built-in MTP drafter gave about a 22% generation speed-up with three draft tokens at 4-bit on an Apple M5, per Hugging Face measurement (Dec 2026, https://rits.shanghai.nyu.edu/ai/qwen4-35b-a3b-open-weights-day-one-support/).
- NVFP4: 12B model trained on 10T tokens, with loss and accuracy comparable to FP8 (Sep 2025, https://arxiv.org/abs/2509.25149).
- Standard serving metrics are tokens/s, time-to-first-token and inter-token latency; there is no single canonical leaderboard. Artificial Analysis also publishes provider speed and price comparisons.

## Watch list
- Artificial Analysis open-weights pages (https://artificialanalysis.ai/models/open-source/tiny, …/small).
- Hugging Face trending models and the Open LLM community.
- r/LocalLLaMA.
- Raschka's architecture blog.
- vLLM blog (https://vllm.ai/blog) and LMSYS/SGLang blog (https://lmsys.org/blog).
- llama.cpp and Ollama releases.
- Unsloth docs.
- MLSys, OSDI and SOSP; NeurIPS and ICLR efficiency tracks.

## Tripwires
- Open-weight models reach parity with the closed frontier at release, removing the months-long lag.
- Sub-4-bit (e.g. ternary or 2-bit) training or inference becomes lossless and standard, changing the hardware story.
- A sub-4B model that runs on a phone becomes good enough for most agentic coding or analysis tasks, making local-first the default deployment.

## Refresh queries
Run each with the current year, then visit the watch list above and this year's accepted-paper lists for the venues named there.
- "small language model laptop {year}"
- "LLM quantization {year}"
- "open-weight model release {year}"
- "inference serving speculative decoding {year}"
