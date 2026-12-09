---
id: A13
title: "Machine-learning systems and efficiency"
leaves_after: [U37]
hours: 95
frontier_cards: [fc-systems-compute, fc-llm-efficiency]
as_of: 2026-12-09
---

## Scope
How models are trained and served on real hardware: where time and memory go, how work is spread across devices, how numbers are stored in fewer bits, and how a server meets a latency target. The reader leaves able to read an MLSys or SOSP paper, profile a small model, and reproduce a speed or memory result on a laptop or free GPU. Model design for its own sake is A01; compilers and chip design are out of scope except where they set a cost.

## What the trunk already gave you
- **U05** (*Count the cost* seeded): counting multiplications in a matrix product.
- **U25**: the KV cache built, so each new token is cheap.
- **U26**: low-rank adapters and distillation, built.
- **U37** (K-SCALE, *Count the cost*): parameters, operations and memory counted by hand; why batches suit a GPU; mixed precision; running on a free cloud GPU; loss against compute; caching, batching and simple quantisation built on the reader's model. How training is spread over many machines was only met.
- **U39**: sampling many answers and voting, which makes serving throughput a reasoning cost.
- **U18, U44** (*Measure it*): intervals, repeated runs; timing needs both.

The trunk counts operations but not bytes moved; the bridges add the memory side of the ledger.

## Bridge units

### B1 · Rooflines and kernels · 8 h
1. The roofline: a kernel is limited by compute or by memory bandwidth, decided by its arithmetic intensity (operations per byte moved) (d).
2. Intensity of a matrix product and of one decoding step at batch size 1; predicting decode speed from bytes per parameter and bandwidth (d).
3. The memory hierarchy: registers, on-chip memory, device memory, host memory (m).
4. Online softmax and tiled attention: exact attention without storing the full score matrix (d, b).
5. Kernel fusion and why fewer passes over memory beat fewer operations (u).
6. Profiling: wall-clock timing with warm-up and repeats, and a framework profiler (b).

Exercises
- **E1.** Derive online softmax, then implement tiled attention in NumPy and check it against naive attention. Atoms D3, I2, G2. `cpu-laptop`. Done when: outputs match to 1e-5 and peak memory stays flat in tile size.
- **E2.** On a free GPU, time naive and fused attention across sequence lengths and place each on a roofline for that device. Atoms S1, S2, X3. `colab-free`. Done when: the plot shows where each crosses from memory- to compute-bound, with five repeats per point.

Cards added: roofline model, tiled exact attention.

### B2 · Spreading training · 8 h
1. Data parallelism and the cost of all-reduce, derived for a ring (d).
2. Memory per device for weights, gradients and optimiser state, and how sharding each (ZeRO stages) divides it (d).
3. Tensor parallelism: splitting an MLP's two matrices by column then row so one communication suffices (d, b simulated).
4. Pipeline parallelism and the bubble fraction as a function of micro-batches (d).
5. Expert and context parallelism (m).
6. Low-precision formats: exponent, mantissa, block scaling factors; fake quantisation in training (d, b).

Exercises
- **E1.** Simulate two-way tensor parallelism on CPU by splitting the U24 MLP into shards in one process and checking outputs and gradients against the unsplit model. Atoms I1, I5, G2. `cpu-laptop`. Done when: both match to numerical precision.
- **E2.** Compute memory per device for a 7B model under plain data parallelism and ZeRO stages 1–3 on eight devices. Atoms D5, D6. `cpu-laptop`. Done when: the table matches a script's count.
- **E3.** Train nanoGPT on the Page in FP32, BF16 and simulated FP8 and FP4 fake quantisation, with and without per-block scales. Atoms X1, X5, G3. `colab-free`. Done when: loss curves show where each format breaks, two seeds each.

Cards added: ZeRO sharding, tensor parallelism, block-scaled low precision.

### B3 · Serving · 8 h
1. Prefill as compute-bound, decode as memory-bound, from B1 (d).
2. Paged KV cache: fixed blocks and a page table, so memory fragments little (b).
3. Continuous batching: admitting and retiring requests every step (b).
4. Throughput, time to first token, inter-token latency, and goodput under a latency target (u).
5. Speculative decoding: proof that draft-and-verify by rejection sampling leaves the target distribution unchanged (d, b).
6. Weight-only quantisation with outlier handling: why a few channels need protecting (u).

Exercises
- **E1.** Write a discrete-event simulator of a server with static versus continuous batching and a paged cache; feed it a mixed trace of short chat and long reasoning requests. Atoms I1, C2, X1. `cpu-laptop`. Done when: throughput and 95th-percentile latency are reported for both.
- **E2.** Prove speculative decoding is lossless for one draft token, then implement it with a small draft model on the U25 setup and confirm identical greedy output. Atoms D4, I2, G1. `cpu-laptop`. Done when: outputs match and acceptance rate is logged.

Cards added: paged KV cache, continuous batching, speculative decoding.

## The ladder (seed, dated)

1. **Megatron-LM**, Shoeybi, 2019, arXiv 1909.08053, https://arxiv.org/abs/1909.08053. *Moved* (from single-device training): Finder, one device → layers split across devices with few communications. Questions: Where are the two all-reduces in a transformer block? Why split by column then row? What limits scaling within a node?
2. **ZeRO**, Rajbhandari, 2019, arXiv 1910.02054, https://arxiv.org/abs/1910.02054. *Moved*: Finder, every device holds a full copy → optimiser state, gradients and weights sharded. Questions: What does each stage remove? What extra communication does it cost? Why is optimiser state the first target?
3. **FlashAttention**, Dao, 2022, NeurIPS, arXiv 2205.14135, https://arxiv.org/abs/2205.14135. *Moved*: Finder at both stages, same exact result computed with far fewer memory passes; Evidence, a cost model in bytes, not operations. Questions: What is recomputed in the backward pass, and why is that cheaper? Which sizes fit on chip? Where does the speed-up shrink?
4. **Fast Inference from Transformers via Speculative Decoding**, Leviathan, 2022, ICML 2023, arXiv 2211.17192, https://arxiv.org/abs/2211.17192. *Moved*: Finder at use, one token per large-model pass → several, with Evidence that the output distribution is unchanged. Questions: What sets the acceptance rate? Why is it lossless? When does it slow things down?
5. **GPTQ**, Frantar, 2022, ICLR 2023, arXiv 2210.17323, https://arxiv.org/abs/2210.17323. *Moved*: Shape, 16-bit weights → 3–4-bit weights found by a one-shot second-order correction. Questions: What error is minimised, layer by layer? What role does the inverse Hessian play? What calibration data is needed?
6. **Efficient Memory Management for Large Language Model Serving with PagedAttention** (vLLM), Kwon, 2023, SOSP, arXiv 2309.06180, https://arxiv.org/abs/2309.06180. *Moved*: Finder at use, contiguous per-request cache → paged blocks shared across requests. Questions: What fragmentation is removed? How does sharing help parallel sampling? What is the block-size trade-off?
7. **DistServe**, Zhong, 2024, OSDI, arXiv 2401.09670, https://arxiv.org/abs/2401.09670. *Moved*: Goal, throughput → goodput under latency targets; Finder, prefill and decode on separate devices. Questions: Why do the two phases interfere? What is transferred between them? How is placement chosen?
8. **DeepSeek-V3 Technical Report**, DeepSeek-AI, 2024, arXiv 2412.19437, https://arxiv.org/abs/2412.19437. *Moved*: Shape and Finder designed together: FP8 training, MoE and pipeline schedule chosen for the hardware. Questions: Which operations stay in higher precision? How is expert communication overlapped? Which choices are model and which systems?
9. **Pretraining Large Language Models with NVFP4**, NVIDIA (Abecassis), 2025, arXiv 2509.25149, https://arxiv.org/abs/2509.25149. *Moved*: Shape of the numbers in training, 8-bit → 4-bit with block scales and a recipe for stability. Questions: Which layers stay in higher precision? Where do 4-bit values lose most information, and how does the recipe compensate? How is the comparison to FP8 controlled?
10. **Beyond the buzz: a pragmatic take on inference disaggregation**, Mitra, 2026, MLSys, https://proceedings.mlsys.org/paper_files/paper/2026/hash/d49cee5f3a79d97d719df255689d83d7-Abstract-Conference.html. *Moved*: Evidence, single-system claims → a broad design-space study of when rung 7's idea pays. Questions: Which workloads gain and which lose? How large must the model be? What would you measure before adopting it?

Side rungs: QLoRA (Dettmers, 2305.14314); AWQ (Lin, 2306.00978); EAGLE-3 (Li, 2503.01840) for current drafters; DeepSeek-V4 (2606.19348) for cache reduction by architecture. Rungs 9–10 are provisional.

## Reproductions
1. **Tiled against naive attention (rung 3).** NumPy on CPU for correctness and memory, then a Triton or PyTorch version on a free GPU for time, sequence lengths 512 to 8,192. `colab-free`. Survives: memory linear rather than quadratic in length, speed-up from fewer memory passes. Does not survive: absolute speed-ups, which depend on the device and on hand-tuned kernels.
2. **Quantisation sweep (rung 5).** One small open model (for example Qwen3.5-0.8B) as GGUF at Q8_0, Q6_K, Q4_K_M and Q3_K; perplexity on 5,000 tokens of wikitext with `llama-perplexity`, tokens per second, and RAM, on one CPU core. `cpu-laptop`. Survives: quality nearly flat to about 4 bits then falling sharply; speed tracking bytes moved. Does not survive: the effect on long reasoning, which short-text perplexity does not measure.
3. **Prefill and decode under load (rungs 6–7).** vLLM on a free GPU with a 0.5–1B model; sweep batch size and context length; plot throughput, time to first token and inter-token latency. `colab-free`. Survives: decode is memory-bound and gains from batching until the cache fills; prefill saturates compute early. Does not survive: multi-device disaggregation, which needs more than one GPU.

## Extensions
- On reproduction 1, change the tile size across four values. Predict the best one from on-chip memory size; run; report.
- On reproduction 2, quantise a 2B model at Q3_K and compare it with the 0.8B at Q8_0 at equal RAM. Predict the winner; run; report.
- On reproduction 3, turn on speculative decoding with a smaller same-tokeniser draft. Predict how the speed-up changes with batch size; run; report.

## First projects
- **Quantisation and long reasoning.** Open: whether 4-bit and lower hurt long chain-of-thought more than short answers. Compare a small thinking model at four quantisation levels on 100 GSM8K items, scoring accuracy against trace length. Result: an error rate that does or does not grow with length.
- **Draft acceptance on reasoning traces.** Open: acceptance rates on reasoning compared with chat, and how draft length should adapt. Log acceptance by position on both kinds of trace. Result: a curve and a simple adaptive rule tested against fixed length.
- **Memory-matched model choice.** Open: at a fixed laptop memory budget, a larger MoE at 3-bit or a smaller dense model at 8-bit? Compare two models at equal RAM on three small tasks. Result: the budget at which the answer flips.
- **Cache eviction without retraining.** Open: whether the KV cache can be pruned at inference and keep long-context recall. Implement two eviction rules on a 0.5B model and test synthetic key–value recall. Result: recall against cache size for each rule.
- **Mixed-workload scheduling.** Open: scheduling long agent contexts, chat and reasoning traces together under latency targets. Extend the B3 simulator with two policies and a real request-length trace. Result: goodput for each policy.

## Watch list
MLSys, OSDI, SOSP, ASPLOS, ISCA, Hot Chips; MLPerf rounds; Epoch AI trends; SemiAnalysis; vLLM, SGLang/LMSYS and PyTorch blogs; llama.cpp and Ollama releases; NVIDIA, AMD and TPU technical blogs; Artificial Analysis; IEA reports.

## Regeneration notes
Re-research: rungs 9–10 and side rungs; small models and GGUF levels for reproduction 2; whether FP4 has become standard in training; serving support for hybrid linear-attention models. Tripwires that change bridge units: a non-GPU architecture winning a mainstream MLPerf frontier-LLM training category (revise B1's hierarchy and B2); power rather than chips becoming the binding cap (add energy accounting to B1); decentralised low-communication training producing a frontier-competitive model (add to B2); sub-4-bit training or inference becoming lossless and standard (revise B2 item 6 and B3 item 6); open weights reaching parity at release, or phone-sized models sufficing for most agentic work (revise the scope towards local-first deployment).
