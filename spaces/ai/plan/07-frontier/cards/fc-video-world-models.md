---
id: fc-video-world-models
title: Video generation and world models
as_of: '2026-12-09'
review_by: '2027-03-09'
volatility: fast
feeds_units:
- U41
feeds_ascents:
- A06
- A08
source: evidence/research/frontier_generative_multimodal_embodied.md
---

# Video generation and world models

As of 9 December 2026. Review by 9 March 2027. Statements about 2025 or later carry a URL; anything marked [unverified] may not be used to fill a slot.

## State of play
Text/image-to-video is dominated by latent diffusion/flow transformers over spatio-temporal VAE latents, now generating synchronized audio (Sora 2, Sept 2025, https://openai.com/index/sora-2/). Open weights are competitive: on the Artificial Analysis text-to-video arena (Dec 2026) Wan 3.0 ties for first with a closed model (https://artificialanalysis.ai/video/leaderboard/text-to-video). The fastest-moving strand is the interactive "world model": causal, frame-by-frame autoregressive video diffusion trained to match its own rollouts (Self Forcing, https://arxiv.org/abs/2506.08009) that runs in real time under user or action control. Google DeepMind's Genie 3 (Aug 2025) and Genie 4 (Oct 2026, up to ~2 minutes of consistent interaction with native audio) are the reference systems (https://techcrunch.com/2026/10/27/googles-genie-4-world-model-adds-audio-more-realistic-worlds-and-real-time-steering/). One camp argues pixel generators are the road to general simulators; another (Meta's JEPA line) argues for predicting in representation space, not pixels, for planning (https://arxiv.org/abs/2506.09985).

## Durable vs moving
Durable:
- World model = learned transition model p(next observation | history, action); used for imagination-based planning/RL (Ha & Schmidhuber; Dreamer).
- Video diffusion over compressed spatio-temporal latents with transformer backbones; patchified "spacetime" tokens.
- Core failure modes: drift/error accumulation over long rollouts, object permanence, physics violations.
- Evaluation remains a mix of FVD-style metrics, VBench-style attribute suites and human preference.

Moving:
- Bidirectional clip generation -> causal autoregressive streaming with KV caches, distilled to few steps (Self Forcing NeurIPS 2025, https://arxiv.org/abs/2506.08009; LongLive, https://www.alphaxiv.org/abs/2509.22622).
- Explicit long-horizon memory for revisiting places (RELIC, https://www.alphaxiv.org/abs/2512.04040; Matrix-Game 3.0, https://www.alphaxiv.org/abs/2604.08995).
- Joint audio-video generation as a default product feature (Sora 2; Genie 4).
- "Video models as generalist vision models": Veo 3 shows zero-shot perception, editing and simple visual reasoning (https://arxiv.org/abs/2509.20328).
- World models used to train and evaluate robot policies (NVIDIA Cosmos, https://arxiv.org/abs/2501.03575; Runway and Genie 4 robotics demos, https://www.deeplearning.ai/the-batch/world-models-become-robot-playgrounds/).

## Paper ladder
1. World Models — Ha & Schmidhuber, 2018, NeurIPS 2018, arXiv 1803.10122, https://arxiv.org/abs/1803.10122 — VAE + RNN dynamics; train a controller inside the "dream".
2. Mastering Diverse Domains through World Models (DreamerV3) — Hafner et al., 2023 (Nature 2025), arXiv 2301.04104, https://arxiv.org/abs/2301.04104 — latent world model RL that works across domains with fixed hyperparameters.
3. Video Diffusion Models — Ho et al., 2022, NeurIPS 2022, arXiv 2204.03458, https://arxiv.org/abs/2204.03458 — extends diffusion to video with space-time factorised U-Nets.
4. Genie: Generative Interactive Environments — Bruce et al., 2024, ICML 2024, arXiv 2402.15391, https://arxiv.org/abs/2402.15391 — learns latent actions from unlabeled video to make playable worlds.
5. Cosmos World Foundation Model Platform for Physical AI — NVIDIA (Agarwal et al.), 2025, arXiv 2501.03575, https://arxiv.org/abs/2501.03575 — open video world models and tokenizers aimed at robotics/driving.
6. Wan: Open and Advanced Large-Scale Video Generative Models — Wan Team (Alibaba), 2025, arXiv 2503.20314, https://arxiv.org/abs/2503.20314 — the most-used open video DiT family; the base for much academic world-model work.
7. Self Forcing: Bridging the Train-Test Gap in Autoregressive Video Diffusion — Huang et al., 2025, NeurIPS 2025, arXiv 2506.08009, https://arxiv.org/abs/2506.08009 — trains causal video diffusion on its own rollouts; real-time streaming.
8. V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning — Assran et al., 2025, arXiv 2506.09985, https://arxiv.org/abs/2506.09985 — the non-generative counter-position: latent prediction used for zero-shot robot planning.
9. Video Models are Zero-Shot Learners and Reasoners — Wiedemer et al., 2025, arXiv 2509.20328 (ICML 2026 per https://icml.cc/virtual/2026/76615), https://arxiv.org/abs/2509.20328 — argues video models are becoming vision foundation models, as LLMs did for text.
Primary write-ups to pair: Genie 3 blog (Aug 2025), https://deepmind.google/blog/genie-3-a-new-frontier-for-world-models/; Sora 2 (Sept 2025), https://openai.com/index/sora-2/.

## Open problems
- How can a streaming video world model remember a scene for minutes to hours without its cost growing with history (memory vs. drift)?
- How do we measure whether a video model's "physics" is right, rather than plausible-looking (and do such benchmarks track downstream robot usefulness)?
- Does a policy's success inside a learned world model predict its real-world success, and when does it fail to?
- Pixel generation vs representation-space prediction for planning: which gives better control per unit compute?
- How to get precise action/camera conditioning from mostly action-free internet video (latent actions, inverse dynamics)?

## Laptop-scale reproductions
- Ha & Schmidhuber "World Models" on CarRacing or a simplified grid/Pong environment at small size on CPU/Colab: VAE -> MDN-RNN -> linear controller trained in the dream. Lesson: the generative model doubles as a simulator, and dream-trained policies exploit model errors.
- Nano World Models Colab quickstart (free GPU runtime): load the pretrained Point Maze action-conditioned diffusion-forcing model and compare predicted vs real frames over longer horizons (https://raw.githubusercontent.com/simchowitzlabpublic/nano-world-model/main/README.md; paper https://arxiv.org/abs/2605.23993). Lesson: action conditioning plus diffusion forcing, and how error compounds with rollout length.
- Wan2.1-T2V-1.3B inference (needs ~8.2 GB VRAM; ~4 min for 5 s 480p on an RTX 4090 per the model card, so slower on a free T4) — https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B. Lesson: cost structure of video diffusion (steps x frames x resolution) and the quality/compute trade of step count.

## Benchmarks and numbers
- Artificial Analysis text-to-video arena (with audio), fetched Dec 2026: Utopai X and Wan 3.0 tied at Elo 1172, followed by MiniMax H3, Seedance 2.5, FLUX 3 Max, Gemini Omni Flash 1.2 — https://artificialanalysis.ai/video/leaderboard/text-to-video. LMArena video arena: https://lmarena.ai/leaderboard/text-to-video
- VBench (Huang et al., arXiv 2311.17982, https://arxiv.org/abs/2311.17982): standard attribute-wise automatic suite.
- Interactive world model evaluation is unsettled; new multi-turn benchmarks such as WBench (May 2026, https://www.alphaxiv.org/abs/2605.25874). No consensus best number.
- Genie 4 consistency horizon: up to ~2 minutes, double Genie 3 (Oct 2026) — https://techcrunch.com/2026/10/27/googles-genie-4-world-model-adds-audio-more-realistic-worlds-and-real-time-steering/
- Robotics use: a Gemini model generating MuJoCo simulations from a photo raised a real-robot policy's success from 56% to 75% (reported Nov 2026, no paper) — https://www.deeplearning.ai/the-batch/world-models-become-robot-playgrounds/

## Watch list
- Google DeepMind blog (Genie, Veo), OpenAI (Sora), Runway research, NVIDIA Cosmos (https://research.nvidia.com/labs/cosmos-lab/cosmos-predict1), Meta FAIR (V-JEPA), World Labs, Wan/Qwen, Tencent Hunyuan, Skywork (Matrix-Game).
- Artificial Analysis / LMArena video arenas; alphaXiv trending; CVPR 2026 and NeurIPS 2026 workshops on world models.
- Survey: A Survey of Interactive Generative Video (2025), https://www.alphaxiv.org/abs/2504.21853.

## Tripwires
- A learned world model is shown to replace a physics simulator for training robot policies that transfer to reality at scale, with quantitative evidence across tasks.
- Hour-long, persistent, consistent interactive worlds at real-time rates (memory problem solved).
- Representation-space world models (JEPA-style) clearly beat pixel-generative ones for control, shifting the field away from pixel generation as the path to simulators.

## Refresh queries
Run each with the current year, then visit the watch list above and this year's accepted-paper lists for the venues named there.
- "video generation model {year}"
- "interactive world model {year}"
- "world model benchmark {year}"
