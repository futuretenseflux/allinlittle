---
id: fc-speech
title: Speech and audio
as_of: '2026-12-09'
review_by: '2027-06-07'
volatility: medium
feeds_units:
- U41
feeds_ascents:
- A06
source: evidence/research/frontier_generative_multimodal_embodied.md
---

# Speech and audio

As of 9 December 2026. Review by 7 June 2027. Statements about 2025 or later carry a URL; anything marked [unverified] may not be used to fill a slot.

## State of play
ASR: open models from Cohere, IBM, NVIDIA and Qwen have caught up with or passed Whisper; the Open ASR Leaderboard's best average English WER is about 5.3–5.4% versus 7.44% for Whisper Large v3 (https://benchmarklist.com/benchmarks/open_asr_leaderboard/, https://rits.shanghai.nyu.edu/ai/cohere-transcribe-2b-open-source-asr-model-takes-1-on-leaderboard/). The winning recipe is a Conformer/speech encoder feeding an LLM decoder, while CTC/TDT decoders remain 10–100x faster at slightly higher error (https://huggingface.co/blog/open-asr-leaderboard). TTS is dominated by codec-token language models, often paired with flow-matching/diffusion acoustic decoders, with 3-second voice cloning now standard (Qwen3-TTS, https://www.alphaxiv.org/abs/2601.15621; Voxtral TTS, https://www.alphaxiv.org/abs/2603.25551). Voice assistants are moving to native speech-to-speech and full-duplex (listen while speaking) models; evaluation now combines reasoning, agentic tool-use and preference (https://artificialanalysis.ai/speech-to-speech). A live debate: cascaded ASR->LLM->TTS (smarter, easier to control) vs end-to-end full-duplex (more natural turn-taking) (https://www.alphaxiv.org/abs/2603.09180). Music: LM-planner + diffusion-transformer hybrids; open ACE-Step 1.5 claims commercial-level quality on consumer GPUs (https://arxiv.org/abs/2602.00744).

## Durable vs moving
Durable:
- Self-supervised speech representations (wav2vec 2.0/HuBERT) and large weakly supervised ASR (Whisper).
- Neural audio codecs (residual vector quantisation) turning audio into tokens for language modelling.
- Encoder-decoder vs CTC/transducer trade-off between accuracy and throughput; WER as the core ASR metric, MOS/speaker-similarity for TTS.
- Separate "semantic" and "acoustic" token levels (AudioLM lineage).

Moving:
- LLM-decoder ASR overtaking Whisper on public leaderboards (Nov 2025–May 2026, https://huggingface.co/blog/open-asr-leaderboard).
- Full-duplex spoken dialogue models proliferating (Moshi lineage; Kyutai interactivity alignment https://www.alphaxiv.org/abs/2606.11167; NVIDIA open full-duplex model with tool calling https://www.alphaxiv.org/abs/2609.21967) plus dedicated benchmarks (Full-Duplex-Bench, https://www.alphaxiv.org/abs/2503.04721).
- Speech-to-speech evaluated as agents (τ-Voice, task success) rather than only as audio quality (https://artificialanalysis.ai/speech-to-speech).
- RL applied to LLM-based ASR/TTS (https://www.alphaxiv.org/abs/2509.18569).
- Open music generation reaching local/consumer hardware (ACE-Step 1.5, Feb 2026).

## Paper ladder
1. wav2vec 2.0 — Baevski et al., 2020, NeurIPS 2020, arXiv 2006.11477, https://arxiv.org/abs/2006.11477 — self-supervised speech pretraining with masked contrastive learning.
2. Robust Speech Recognition via Large-Scale Weak Supervision (Whisper) — Radford et al., 2022, ICML 2023, arXiv 2212.04356, https://arxiv.org/abs/2212.04356 — 680k hours of weak labels; still the multilingual baseline.
3. AudioLM — Borsos et al., 2022, arXiv 2209.03143, https://arxiv.org/abs/2209.03143 — semantic + acoustic token hierarchy for audio language modelling.
4. Neural Codec Language Models are Zero-Shot TTS Synthesizers (VALL-E) — Wang et al., 2023, arXiv 2301.02111, https://arxiv.org/abs/2301.02111 — TTS as language modelling over codec tokens; 3-second cloning.
5. Simple and Controllable Music Generation (MusicGen) — Copet et al., 2023, NeurIPS 2023, arXiv 2306.05284, https://arxiv.org/abs/2306.05284 — single-stage token LM for music; reference open baseline.
6. Moshi: a speech-text foundation model for real-time dialogue — Défossez et al., 2024, arXiv 2410.00037, https://arxiv.org/abs/2410.00037 — first widely used open full-duplex speech-to-speech model (inner monologue, multi-stream).
7. On the Landscape of Spoken Language Models: A Comprehensive Survey — Arora et al., 2025, arXiv 2504.08528, https://www.alphaxiv.org/abs/2504.08528 — maps the shift to universal spoken language models.
8. Open ASR Leaderboard: Towards Reproducible and Transparent Multilingual and Long-Form Speech Recognition Evaluation — Srivastav et al., 2025, arXiv 2510.06961, https://arxiv.org/abs/2510.06961v2 — standardised evaluation, accuracy vs throughput.
9. Qwen3-TTS Technical Report — Qwen team, 2026, arXiv 2601.15621, https://www.alphaxiv.org/abs/2601.15621 — current open multilingual, streaming, controllable TTS recipe.
Music capstone: ACE-Step 1.5 — Gong et al., 2026, arXiv 2602.00744, https://arxiv.org/abs/2602.00744 — LM planner + DiT, <4 GB VRAM.
(Author names for rows 7–8 are from memory and not re-checked this session: [unverified authors].)

## Open problems
- Can a full-duplex end-to-end model match a cascaded system's reasoning and tool use while keeping natural turn-taking (see https://www.alphaxiv.org/abs/2610.17124)?
- How should turn-taking, interruption and backchannel quality be measured so that benchmarks agree with human judgement?
- How to close the gap between English and low-resource languages in ASR/TTS when 1,000+-language models still trail (https://huggingface.co/blog/open-asr-leaderboard)?
- How to detect and watermark cloned voices robustly as 3-second cloning becomes commodity?
- Which audio tokenisation (semantic vs acoustic, frame rate, continuous vs discrete) gives the best speech LLMs?

## Laptop-scale reproductions
- Run Whisper (small/base) and a Parakeet/Canary or Granite-speech model on LibriSpeech test-clean (a few hundred utterances) on CPU/Colab; compute WER and real-time factor. Lesson: the accuracy vs throughput trade-off between LLM decoders and CTC/TDT decoders reported on the leaderboard.
- Encode and decode audio with a neural codec (EnCodec or Mimi) at different numbers of RVQ codebooks; listen and compute a simple quality metric. Lesson: bitrate vs quality, and why audio LMs model codebook hierarchies.
- Zero-shot voice cloning with an open small TTS model (e.g. Qwen3-TTS small variant or F5-TTS) on Colab, then measure speaker similarity with a speaker-embedding model and WER via ASR. Lesson: how TTS is evaluated (intelligibility + similarity) and how easy cloning is.

## Benchmarks and numbers
- Open ASR Leaderboard (English average WER): granite-speech-4.1-2b 5.33%, Cohere Transcribe 5.42%, granite-4.0-1b-speech 5.52%, canary-qwen-2.5b 5.63% (updated May 6 2026) — https://benchmarklist.com/benchmarks/open_asr_leaderboard/; Whisper Large v3 7.44% (Mar 2026) — https://rits.shanghai.nyu.edu/ai/cohere-transcribe-2b-open-source-asr-model-takes-1-on-leaderboard/
- Artificial Analysis Speech-to-Speech Index (reasoning via Big Bench Audio + τ-Voice agentic + arena + task success; latency separate), retrieved Dec 2026: Phonic 1.1 90.1, Grok Voice 3.0 85.5, Gemini 4 Live 84.7, GPT-Live-1 83.3 — https://artificialanalysis.ai/speech-to-speech
- Full-duplex: Full-Duplex-Bench (Mar 2025) — https://www.alphaxiv.org/abs/2503.04721
- TTS: Seed-TTS-eval WER/SIM and TTS arenas (no single best number verified here).
- Music: no consensus leaderboard; ACE-Step 1.5 reports under 2 s per full song on an A100 — https://arxiv.org/abs/2602.00744

## Watch list
- Interspeech 2026 and ICASSP 2026 (e.g. HumDial full-duplex challenge, https://www.alphaxiv.org/abs/2604.21406).
- Hugging Face Open ASR Leaderboard (https://github.com/huggingface/open_asr_leaderboard); Artificial Analysis speech-to-speech and speech-agent arenas.
- Kyutai, NVIDIA NeMo, Qwen audio, Mistral (Voxtral), IBM Granite, OpenAI/Google realtime voice releases.

## Tripwires
- End-to-end full-duplex models clearly beat cascades on agentic voice benchmarks, making the cascade a legacy design.
- A single open multilingual ASR/TTS model reaches near-English quality across hundreds of languages.
- Reliable, robust audio provenance/watermarking becomes standard, or voice-clone detection is shown to be impossible in practice.

## Refresh queries
Run each with the current year, then visit the watch list above and this year's accepted-paper lists for the venues named there.
- "open ASR leaderboard {year}"
- "speech-to-speech model {year}"
- "text-to-speech model {year}"
- "music generation model {year}"
