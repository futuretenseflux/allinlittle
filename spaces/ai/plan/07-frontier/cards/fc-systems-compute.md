---
id: fc-systems-compute
title: ML systems and compute
as_of: '2026-12-09'
review_by: '2027-03-09'
volatility: fast
feeds_units:
- U37
feeds_ascents:
- A13
source: evidence/research/frontier_science_reasoning_classical_systems.md
---

# ML systems and compute

As of 9 December 2026. Review by 9 March 2027. Statements about 2025 or later carry a URL; anything marked [unverified] may not be used to fill a slot.

## State of play
Frontier training compute keeps growing at about 5x per year, and the largest AI datacentres are approaching 1 GW ([Epoch, Nov 2026](https://epoch.ai/trends)). Training stacks combine 3D/4D parallelism (tensor, pipeline, data/ZeRO, expert and context parallelism) with low precision. FP8 is standard, and 4-bit pretraining (NVFP4) has been demonstrated at scale ([arXiv 2509.25149](https://arxiv.org/abs/2509.25149v1)). The benchmark pace: Llama 3.1 405B trains to target in about 7 minutes on 8,192 GB200s ([MLPerf Training 6.0](https://developer.nvidia.com/blog/nvidia-blackwell-tops-mlperf-training-6-0-with-industry-leading-scale-and-performance)). Inference is now where most systems work happens. The core techniques are paged KV caches, continuous batching, speculative decoding, MoE expert parallelism, and prefill/decode disaggregation. Disaggregation is itself debated: an MLSys 2026 study finds it pays mainly for prefill-heavy workloads and large models ([MLSys 2026](https://proceedings.mlsys.org/paper_files/paper/2026/hash/d49cee5f3a79d97d719df255689d83d7-Abstract-Conference.html)). Energy is a binding constraint ([IEA via S&P](https://www.spglobal.com/commodity-insights/en/news-research/latest-news/electric-power/041025-global-data-center-power-demand-to-double-by-2030-on-ai-surge-iea)).

## Durable vs moving
- Durable: roofline thinking (compute versus memory-bandwidth bound); IO-aware kernels (FlashAttention lineage); the data/tensor/pipeline parallelism taxonomy and ZeRO-style sharding; KV-cache management as the core inference problem; MLPerf as the shared yardstick.
- Moving: 4-bit training and inference formats (NVFP4/MXFP4) moving from research to production recipes ([NVFP4](https://arxiv.org/abs/2509.25149v1)).
- Moving: disaggregated and colocated prefill/decode serving tuned per model, as in public SGLang recipes for DeepSeek-V4.1 ([LMSYS, Nov 2026](https://www.lmsys.org/blog/2026-11-19-deepseek-v41-h20)).
- Moving: hybrid linear-attention/SSM models becoming first-class in serving engines ([PyTorch/vLLM blog](https://pytorch.org/blog/hybrid-models-as-first-class-citizens-in-vllm/)).
- Moving: datacentre scale (1M+ H100-equivalents at one site) and power procurement as research-relevant constraints ([Epoch](https://epoch.ai/trends)).

## Paper ladder
1. Megatron-LM: training multi-billion parameter language models using model parallelism — Shoeybi et al., 2019, arXiv 1909.08053 — https://arxiv.org/abs/1909.08053 — tensor parallelism.
2. ZeRO: memory optimizations toward training trillion parameter models — Rajbhandari et al., 2019, arXiv 1910.02054 — https://arxiv.org/abs/1910.02054 — sharded data parallelism (the basis of FSDP).
3. FlashAttention: fast and memory-efficient exact attention with IO-awareness — Dao et al., 2022, arXiv 2205.14135 — https://arxiv.org/abs/2205.14135 — the kernel-design mindset.
4. Efficient memory management for LLM serving with PagedAttention (vLLM) — Kwon et al., 2023, SOSP / arXiv 2309.06180 — https://arxiv.org/abs/2309.06180 — the modern serving baseline.
5. DistServe: disaggregating prefill and decoding for goodput-optimized LLM serving — Zhong et al., 2024, OSDI / arXiv 2401.09670 — https://arxiv.org/abs/2401.09670 — origin of prefill/decode disaggregation.
6. DeepSeek-V3 technical report — DeepSeek-AI, 2024, arXiv 2412.19437 — https://arxiv.org/abs/2412.19437 — FP8 training, MoE and pipeline co-design at frontier scale on a budget.
7. Pretraining large language models with NVFP4 — NVIDIA, 2025, arXiv 2509.25149 — https://arxiv.org/abs/2509.25149v1 — 4-bit pretraining recipe.
8. Beyond the buzz: a pragmatic take on inference disaggregation — Mitra et al., 2026, MLSys — https://proceedings.mlsys.org/paper_files/paper/2026/hash/d49cee5f3a79d97d719df255689d83d7-Abstract-Conference.html — large design-space study of when disaggregation helps.

## Open problems
- At what scale and for which layers does 4-bit training stay stable, and what recipe choices matter most?
- How should serving systems schedule mixed workloads (long-context agents, short chat, reasoning traces) under latency SLOs?
- Can fault tolerance and checkpointing keep up at 100k+ accelerators without losing a large fraction of goodput?
- What are energy-per-token and energy-per-capability trends, measured with consistent methods?
- How should KV-cache compression or offload be co-designed with model architecture (MLA, sliding window, hybrids)?

## Laptop-scale reproductions
- Implement naive versus tiled (Flash-style) attention in Triton or NumPy on a free Colab GPU and measure memory and time against sequence length. Lesson: IO-awareness.
- Run vLLM (or llama.cpp on CPU) with a 0.5–1B model and sweep batch size and context length to plot throughput and latency. Lesson: memory-bound decode versus compute-bound prefill.
- Train a small GPT (nanoGPT) in FP32, BF16 and simulated FP8/FP4 fake-quantisation and compare loss curves. Lesson: where low precision breaks.

## Benchmarks and numbers
- MLPerf Training 6.0: Llama 3.1 405B in 7.07 min on 8,192 GB200 GPUs (Jun 2026): https://developer.nvidia.com/blog/nvidia-blackwell-tops-mlperf-training-6-0-with-industry-leading-scale-and-performance
- Training compute growth about 5x per year since 2020; AI-chip performance per dollar up about 49% per year; largest datacentre (Colossus 2) about 1.5M H100-equivalents (Epoch, updated 5 Nov 2026): https://epoch.ai/trends
- Datacentre electricity about 415 TWh in 2024, projected 945 TWh by 2030 (IEA, Apr 2025): https://www.spglobal.com/commodity-insights/en/news-research/latest-news/electric-power/041025-global-data-center-power-demand-to-double-by-2030-on-ai-surge-iea
- Example serving gain: DeepSeek-V4.1-Flash intra-node prefill/decode disaggregation gives 2.91x output throughput versus a TP4 baseline on H20-3e (Nov 2026): https://www.lmsys.org/blog/2026-11-19-deepseek-v41-h20

## Watch list
MLSys, OSDI/SOSP, ASPLOS, ISCA, Hot Chips; MLPerf Training and Inference rounds (MLCommons); Epoch AI trends and data hub; SemiAnalysis; vLLM, SGLang/LMSYS, PyTorch blogs; NVIDIA, AMD, Google TPU technical blogs; IEA energy reports.

## Tripwires
- A non-GPU architecture (wafer-scale, photonic, analogue in-memory) wins a mainstream MLPerf frontier-LLM training category.
- Power, not chips, becomes the publicly binding cap, so that frontier training compute growth falls well below about 5x per year for two or more years.
- Decentralised or low-communication training (DiLoCo-style) produces a frontier-competitive model.

## Refresh queries
Run each with the current year, then visit the watch list above and this year's accepted-paper lists for the venues named there.
- "AI accelerator {year}"
- "low-precision training {year}"
- "distributed training LLM {year}"
- "AI compute energy trend {year}"
- "inference serving {year}"
