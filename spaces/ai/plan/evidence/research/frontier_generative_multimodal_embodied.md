# Frontier research: generative, multimodal and embodied AI (as of 9 Dec 2026)

Scope: (1) diffusion / flow matching / few-step and image generation; (2) video generation and world models; (3) vision and vision-language models; (4) speech and audio; (5) robotics and embodied AI.
Method note: claims about 2025–2026 carry a URL. Search snippets in this session mostly returned links only, so numbers were confirmed by fetching arXiv abstract pages or leaderboards where possible; anything not confirmed is marked [unverified]. Pre-2025 foundational papers are cited with their well-known arXiv ids.

---

## 1. Diffusion models, flow matching, few-step generation; image generation

### 1. State of play
Latent diffusion/flow transformers trained with a flow-matching (rectified-flow) objective remain the workhorse for images; the frontier moved on three fronts. (a) Few-step: a family of "flow map" methods (consistency models, MeanFlow, Align Your Flow, Drifting) now trains one-step generators from scratch with ImageNet-256 FID around 1.5, close to many-step models (https://arxiv.org/abs/2602.04770v1). (b) Latent space: frozen self-supervised encoders (DINOv2/SigLIP) are replacing VAEs as diffusion latents (RAE, ICLR 2026, https://arxiv.org/abs/2510.11690), while another camp argues for dropping latents entirely and generating pixels directly (pixel MeanFlow, https://arxiv.org/abs/2601.22158). (c) Products: the top text-to-image systems are closed models from OpenAI, Google and Microsoft (https://artificialanalysis.ai/text-to-image/arena/leaderboard-text); researchers disagree whether "unified" autoregressive-plus-diffusion multimodal models (one transformer for understanding and generation) beat specialised diffusion generators, and many open unified models appeared in 2025–26 (e.g. https://www.alphaxiv.org/abs/2601.02204).

### 2. Durable vs moving
Durable (5+ years):
- Denoising / score-matching view: learn a vector field that transports noise to data; sampling = integrating an ODE/SDE.
- Classifier-free guidance as the main fidelity/diversity knob.
- Latent-space generation with a separately trained autoencoder for cost reasons; transformer backbones (DiT) with adaptive-norm conditioning.
- Distillation of a slow teacher into a fast student (progressive distillation, consistency, distribution matching).
- FID on ImageNet class-conditional as the lab benchmark; human preference arenas for text-to-image.

Moving (last ~18 months):
- One-step generation trained from scratch, no teacher: MeanFlow (NeurIPS 2025 oral, FID 3.43 at 1 NFE, https://arxiv.org/abs/2505.13447v1) then Drifting (FID 1.54 latent / 1.61 pixel at 1 NFE, NeurIPS 2026 oral, https://neurips.cc/virtual/2026/oral/154241).
- The autoencoder question: representation autoencoders (frozen DINOv2 encoder + trained decoder) reach FID 1.13 with guidance (https://arxiv.org/abs/2510.11690); latent-free pixel generators close the gap (https://arxiv.org/abs/2601.22158).
- Unified multimodal models (Show-o2, BAGEL-style, NextFlow trained on 6T interleaved tokens, https://www.alphaxiv.org/abs/2601.02204) and RL post-training of image generators (X-Omni, https://www.alphaxiv.org/abs/2507.22058).
- Commercial frontier is now native-multimodal LLM image generators with strong text rendering and editing (GPT Image, Nano Banana lines), see https://artificialanalysis.ai/text-to-image/arena/leaderboard-text.

### 3. Paper ladder
1. Denoising Diffusion Probabilistic Models — Ho et al., 2020, NeurIPS 2020, arXiv 2006.11239, https://arxiv.org/abs/2006.11239 — the modern starting point: noise-prediction objective and simple sampler.
2. Score-Based Generative Modeling through SDEs — Song et al., 2021, ICLR 2021, arXiv 2011.13456, https://arxiv.org/abs/2011.13456 — unifies diffusion as SDEs and introduces the probability-flow ODE.
3. High-Resolution Image Synthesis with Latent Diffusion Models — Rombach et al., 2022, CVPR 2022, arXiv 2112.10752, https://arxiv.org/abs/2112.10752 — latent diffusion; the Stable Diffusion recipe.
4. Flow Matching for Generative Modeling — Lipman et al., 2023, ICLR 2023, arXiv 2210.02747, https://arxiv.org/abs/2210.02747 — simulation-free regression on a conditional velocity field; today's default objective (read with Rectified Flow, Liu et al., arXiv 2209.03003).
5. Scalable Diffusion Models with Transformers (DiT) — Peebles & Xie, 2023, ICCV 2023, arXiv 2212.09748, https://arxiv.org/abs/2212.09748 — transformer backbone that scales; basis of SD3/FLUX-class models.
6. Consistency Models — Song et al., 2023, ICML 2023, arXiv 2303.01469, https://arxiv.org/abs/2303.01469 — first clean one/few-step formulation; ancestor of flow-map methods.
7. Mean Flows for One-step Generative Modeling — Geng et al., 2025, NeurIPS 2025 oral, arXiv 2505.13447, https://arxiv.org/abs/2505.13447v1 — learn the average velocity over an interval; 1-NFE FID 3.43 from scratch.
8. Diffusion Transformers with Representation Autoencoders — Zheng et al., 2025, ICLR 2026, arXiv 2510.11690, https://arxiv.org/abs/2510.11690 — replaces VAE latents with frozen representation-encoder latents; FID 1.13.
9. Generative Modeling via Drifting — Deng et al., 2026, NeurIPS 2026 oral, arXiv 2602.04770, https://arxiv.org/abs/2602.04770v1 — moves the iteration into training; one-step FID 1.54 (latent) / 1.61 (pixel).
Optional side rung (autoregressive images): Visual Autoregressive Modeling (VAR) — Tian et al., 2024, NeurIPS 2024, arXiv 2404.02905, https://arxiv.org/abs/2404.02905 — next-scale prediction made AR competitive with diffusion.

### 4. Open problems
- Why do one-step models trained from scratch (MeanFlow, Drifting) work, and what is the right theory of their training targets (see moment/Legendre analyses, https://www.alphaxiv.org/abs/2612.02347)?
- Should diffusion operate in VAE latents, semantic-encoder latents, or pixels, and how does the choice interact with model scale and resolution?
- Can a single unified model match specialised generators on both understanding and generation, or is there a real trade-off?
- How to evaluate text-to-image beyond FID and arenas (compositionality, counting, text rendering) with metrics that track human judgement?
- How to do reliable reward/RL fine-tuning of image generators without reward hacking or diversity collapse?

### 5. Laptop-scale reproductions
- 2D flow matching vs diffusion on toy distributions (two moons / checkerboard) with a small MLP on CPU, comparing straight vs curved trajectories and steps needed. Lesson: flow matching is regression on a velocity field; rectification straightens paths so fewer steps suffice. Reference code: Meta's `flow_matching` library (Lipman et al., "Flow Matching Guide and Code", arXiv 2412.06264, https://arxiv.org/abs/2412.06264).
- MeanFlow on MNIST/CIFAR-10 at small scale on a free Colab GPU: train a tiny U-Net with the MeanFlow identity and compare 1-step vs 1-step of a plain flow-matching model. Lesson: the average-velocity target enables one-step sampling without distillation (paper: https://arxiv.org/abs/2505.13447v1).
- Classifier-free guidance sweep with a small pretrained model (e.g. a DiT-XL/2 or small SD checkpoint via diffusers on Colab): vary guidance scale and steps, compute FID on a few thousand samples with clean-fid. Lesson: the guidance fidelity/diversity trade-off and how sensitive FID is to sample count.

### 6. Benchmarks and numbers
- ImageNet 256x256 class-conditional FID-50K:
  - Representation autoencoder DiT: 1.51 without guidance, 1.13 with guidance (Oct 2025) — https://arxiv.org/abs/2510.11690
  - One-step (1 NFE): MeanFlow 3.43 (May 2025) — https://arxiv.org/abs/2505.13447v1; Drifting 1.54 latent / 1.61 pixel (Feb 2026) — https://arxiv.org/abs/2602.04770v1; pixel MeanFlow 2.22 latent-free (Jan 2026) — https://arxiv.org/abs/2601.22158
  - Few-step: a Sept 2026 ByteDance preprint reports FID 1.11 with an end-to-end latent-rollout method — https://www.alphaxiv.org/abs/2609.32376 (number from title only; not independently checked)
- Text-to-image human preference: Artificial Analysis Image Arena (fetched Dec 2026) led by GPT Image 2.6 (Elo 1265), with Nano Banana 3, MAI-Image-2.7 and FLUX 3.1 in the top 8 — https://artificialanalysis.ai/text-to-image/arena/leaderboard-text. LMArena text-to-image leaderboard: https://lmarena.ai/leaderboard/text-to-image
- Compositional benchmarks commonly reported: GenEval, DPG-Bench, T2I-CompBench (no single current best number verified here).

### 7. Watch list
- arXiv cs.CV / cs.LG; alphaXiv trending; NeurIPS/ICLR/ICML/CVPR orals.
- Kaiming He / MIT and Saining Xie / NYU groups (MeanFlow, Drifting, pMF, RAE lineage); NVIDIA Toronto (Align Your Flow, https://research.nvidia.com/labs/toronto-ai/AlignYourFlow).
- Artificial Analysis and LMArena image leaderboards; Black Forest Labs, Google DeepMind, OpenAI, ByteDance Seed and Qwen tech reports.
- Sander Dieleman's blog and the CMU ML blog for explainers (e.g. https://www.cs.cmu.edu/~csd-phd-blog/2026/mean-flows/).

### 8. Tripwires
- One-step generators trained from scratch clearly beat the best multi-step diffusion at scale on text-to-image (not just ImageNet), making "iterative denoising at inference" a historical detail.
- Autoregressive/unified multimodal LLMs become the open-source state of the art for image generation, displacing standalone diffusion transformers.
- Latent-free (pixel) generation becomes standard, removing the VAE from the pipeline.

---

## 2. Video generation and world models

### 1. State of play
Text/image-to-video is dominated by latent diffusion/flow transformers over spatio-temporal VAE latents, now generating synchronized audio (Sora 2, Sept 2025, https://openai.com/index/sora-2/). Open weights are competitive: on the Artificial Analysis text-to-video arena (Dec 2026) Wan 3.0 ties for first with a closed model (https://artificialanalysis.ai/video/leaderboard/text-to-video). The fastest-moving strand is the interactive "world model": causal, frame-by-frame autoregressive video diffusion trained to match its own rollouts (Self Forcing, https://arxiv.org/abs/2506.08009) that runs in real time under user or action control. Google DeepMind's Genie 3 (Aug 2025) and Genie 4 (Oct 2026, up to ~2 minutes of consistent interaction with native audio) are the reference systems (https://techcrunch.com/2026/10/27/googles-genie-4-world-model-adds-audio-more-realistic-worlds-and-real-time-steering/). One camp argues pixel generators are the road to general simulators; another (Meta's JEPA line) argues for predicting in representation space, not pixels, for planning (https://arxiv.org/abs/2506.09985).

### 2. Durable vs moving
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

### 3. Paper ladder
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

### 4. Open problems
- How can a streaming video world model remember a scene for minutes to hours without its cost growing with history (memory vs. drift)?
- How do we measure whether a video model's "physics" is right, rather than plausible-looking (and do such benchmarks track downstream robot usefulness)?
- Does a policy's success inside a learned world model predict its real-world success, and when does it fail to?
- Pixel generation vs representation-space prediction for planning: which gives better control per unit compute?
- How to get precise action/camera conditioning from mostly action-free internet video (latent actions, inverse dynamics)?

### 5. Laptop-scale reproductions
- Ha & Schmidhuber "World Models" on CarRacing or a simplified grid/Pong environment at small size on CPU/Colab: VAE -> MDN-RNN -> linear controller trained in the dream. Lesson: the generative model doubles as a simulator, and dream-trained policies exploit model errors.
- Nano World Models Colab quickstart (free GPU runtime): load the pretrained Point Maze action-conditioned diffusion-forcing model and compare predicted vs real frames over longer horizons (https://raw.githubusercontent.com/simchowitzlabpublic/nano-world-model/main/README.md; paper https://arxiv.org/abs/2605.23993). Lesson: action conditioning plus diffusion forcing, and how error compounds with rollout length.
- Wan2.1-T2V-1.3B inference (needs ~8.2 GB VRAM; ~4 min for 5 s 480p on an RTX 4090 per the model card, so slower on a free T4) — https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B. Lesson: cost structure of video diffusion (steps x frames x resolution) and the quality/compute trade of step count.

### 6. Benchmarks and numbers
- Artificial Analysis text-to-video arena (with audio), fetched Dec 2026: Utopai X and Wan 3.0 tied at Elo 1172, followed by MiniMax H3, Seedance 2.5, FLUX 3 Max, Gemini Omni Flash 1.2 — https://artificialanalysis.ai/video/leaderboard/text-to-video. LMArena video arena: https://lmarena.ai/leaderboard/text-to-video
- VBench (Huang et al., arXiv 2311.17982, https://arxiv.org/abs/2311.17982): standard attribute-wise automatic suite.
- Interactive world model evaluation is unsettled; new multi-turn benchmarks such as WBench (May 2026, https://www.alphaxiv.org/abs/2605.25874). No consensus best number.
- Genie 4 consistency horizon: up to ~2 minutes, double Genie 3 (Oct 2026) — https://techcrunch.com/2026/10/27/googles-genie-4-world-model-adds-audio-more-realistic-worlds-and-real-time-steering/
- Robotics use: a Gemini model generating MuJoCo simulations from a photo raised a real-robot policy's success from 56% to 75% (reported Nov 2026, no paper) — https://www.deeplearning.ai/the-batch/world-models-become-robot-playgrounds/

### 7. Watch list
- Google DeepMind blog (Genie, Veo), OpenAI (Sora), Runway research, NVIDIA Cosmos (https://research.nvidia.com/labs/cosmos-lab/cosmos-predict1), Meta FAIR (V-JEPA), World Labs, Wan/Qwen, Tencent Hunyuan, Skywork (Matrix-Game).
- Artificial Analysis / LMArena video arenas; alphaXiv trending; CVPR 2026 and NeurIPS 2026 workshops on world models.
- Survey: A Survey of Interactive Generative Video (2025), https://www.alphaxiv.org/abs/2504.21853.

### 8. Tripwires
- A learned world model is shown to replace a physics simulator for training robot policies that transfer to reality at scale, with quantitative evidence across tasks.
- Hour-long, persistent, consistent interactive worlds at real-time rates (memory problem solved).
- Representation-space world models (JEPA-style) clearly beat pixel-generative ones for control, shifting the field away from pixel generation as the path to simulators.

---

## 3. Vision and vision-language models

### 1. State of play
Three families of encoders dominate: self-supervised (DINOv3, Aug 2025, trained at 7B scale with a fix for dense-feature degradation, https://arxiv.org/abs/2508.10104), language-supervised (SigLIP 2, Feb 2025, https://arxiv.org/abs/2502.14786) and agglomerative models distilled from several teachers (e.g. https://www.alphaxiv.org/abs/2512.20157). VLMs are a vision encoder plus an LLM, and general frontier LLMs (GPT, Gemini, Qwen, Kimi) now lead VLM benchmarks; MMMU-Pro is near saturation at ~84–86% (https://www.benchlm.ai/benchmarks/mmmuPro). Promptable perception moved from clicks to concepts: SAM 3 detects, segments and tracks every instance of a noun phrase in images and video (https://arxiv.org/abs/2511.16719). 3D went feed-forward: VGGT predicts cameras, depth and point maps in one pass (https://arxiv.org/abs/2503.11651), and CVPR 2026's best paper (D4RT) does the same for dynamic 4D scenes (https://cvpr.thecvf.com/Conferences/2026/News/Best_Papers). An open debate: whether video generators will become the general vision model (https://www.alphaxiv.org/abs/2607.09024) or discriminative encoders stay central.

### 2. Durable vs moving
Durable:
- ViT backbones on patches; contrastive image-text pretraining (CLIP/SigLIP) for open-vocabulary transfer.
- Self-distillation SSL (DINO family) for dense, label-free features; frozen-feature evaluation (linear probe, kNN).
- The VLM recipe: pretrained encoder -> projector -> LLM, trained in stages with instruction data.
- Promptable segmentation with an image encoder + lightweight prompt/mask decoder (SAM).

Moving:
- Scale of SSL (DINOv3 7B; Gram anchoring for dense features), and SSL encoders now used as generative latents (RAE, section 1).
- Concept-prompted segmentation and tracking (SAM 3, Nov 2025) and single-image 3D object/scene reconstruction (SAM 3D, CVPR 2026 honorable mention, https://cvpr.thecvf.com/Conferences/2026/News/Best_Papers).
- Feed-forward 3D/4D geometry replacing optimisation-based SfM in many pipelines (VGGT, VGGT-SLAM 2.0 https://www.alphaxiv.org/abs/2601.19887, D4RT).
- VLMs with "thinking" (RL-trained reasoning over images) and spatial-reasoning focus (e.g. G2VLM, https://www.alphaxiv.org/abs/2511.21688).
- Video models as zero-shot vision generalists (https://arxiv.org/abs/2509.20328; https://www.alphaxiv.org/abs/2607.09024).

### 3. Paper ladder
1. An Image is Worth 16x16 Words (ViT) — Dosovitskiy et al., 2021, ICLR 2021, arXiv 2010.11929, https://arxiv.org/abs/2010.11929 — transformer on patches; the backbone of everything after.
2. Learning Transferable Visual Models From Natural Language Supervision (CLIP) — Radford et al., 2021, ICML 2021, arXiv 2103.00020, https://arxiv.org/abs/2103.00020 — contrastive image-text pretraining and zero-shot transfer.
3. DINOv2: Learning Robust Visual Features without Supervision — Oquab et al., 2023, TMLR, arXiv 2304.07193, https://arxiv.org/abs/2304.07193 — general-purpose frozen SSL features with curated data.
4. Segment Anything — Kirillov et al., 2023, ICCV 2023, arXiv 2304.02643, https://arxiv.org/abs/2304.02643 — promptable segmentation and the data-engine idea.
5. Visual Instruction Tuning (LLaVA) — Liu et al., 2023, NeurIPS 2023, arXiv 2304.08485, https://arxiv.org/abs/2304.08485 — the simple encoder-projector-LLM VLM recipe.
6. SigLIP 2 — Tschannen et al., 2025, arXiv 2502.14786, https://arxiv.org/abs/2502.14786 — sigmoid-loss CLIP successor adding captioning, self-distillation and dense features; the default open VLM encoder.
7. VGGT: Visual Geometry Grounded Transformer — Wang et al., 2025, CVPR 2025 (best paper), arXiv 2503.11651, https://arxiv.org/abs/2503.11651 — feed-forward multi-view 3D in one pass.
8. DINOv3 — Siméoni et al., 2025, arXiv 2508.10104, https://arxiv.org/abs/2508.10104 — SSL scaled to 7B with Gram anchoring for dense features; frozen backbone SOTA on many dense tasks.
9. SAM 3: Segment Anything with Concepts — Carion et al., 2025, arXiv 2511.16719, https://arxiv.org/abs/2511.16719 — open-vocabulary detect/segment/track all instances of a concept.
Recent capstone: Efficiently Reconstructing Dynamic Scenes One D4RT at a Time — Zhang et al., CVPR 2026 Best Paper, https://cvpr.thecvf.com/Conferences/2026/News/Best_Papers [arXiv id not confirmed].

### 4. Open problems
- Why do language-supervised encoders still lag SSL encoders on dense/geometric tasks, and can one encoder be best at both?
- How do we evaluate VLM visual grounding separately from language priors, now that MMMU-style benchmarks saturate?
- Can VLMs do reliable spatial reasoning (counting, metric distances, 3D relations), and does training on 3D reconstruction help?
- Does generative pretraining (video models) produce better general vision features than discriminative SSL at equal compute?
- How to extend feed-forward 3D reconstruction to large, dynamic, long-video scenes without drift?

### 5. Laptop-scale reproductions
- Frozen-feature kNN/linear probe on CIFAR-10 or a small fine-grained dataset with DINOv2/DINOv3 ViT-S vs CLIP/SigLIP 2 base on a laptop CPU or Colab. Lesson: SSL vs language supervision trade-off, and that frozen features are strong.
- Zero-shot classification with SigLIP 2 via Hugging Face transformers, varying prompt templates. Lesson: prompt sensitivity and the open-vocabulary mechanism of contrastive models.
- VGGT or SAM 3 inference on Colab (a handful of photos of a room for VGGT; a few noun-phrase prompts on video frames for SAM 3; code linked from the papers above). Lesson: feed-forward geometry and concept prompts, and where they fail (textureless surfaces, rare concepts).

### 6. Benchmarks and numbers
- MMMU-Pro (lab-reported, Dec 8 2026): top scores 83–85.5%, top three within 1.6 points; flagged as nearing saturation — https://www.benchlm.ai/benchmarks/mmmuPro
- MMMU: top self-reported score 86.0% (Qwen3.6 Plus), page retrieved Oct 2026 — https://llm-stats.com/benchmarks/mmmu
- Frozen-encoder benchmarks: ImageNet linear probe, ADE20K segmentation, NYU depth (see DINOv3 report, https://arxiv.org/abs/2508.10104, for current numbers).
- Segmentation: SA-Co benchmark introduced with SAM 3 (https://arxiv.org/abs/2511.16719); COCO/LVIS for detection.
- Lab-run VLM evaluation toolkit: VLMEvalKit / OpenVLM leaderboard (https://www.alphaxiv.org/abs/2407.11691).

### 7. Watch list
- CVPR / ICCV / ECCV best-paper lists (CVPR 2026: https://cvpr.thecvf.com/Conferences/2026/News/Best_Papers); ECCV 2026 proceedings.
- Meta FAIR / Meta Superintelligence Labs (DINO, SAM, Perception Encoder), Google DeepMind (SigLIP, D4RT), Oxford VGG (VGGT), Qwen-VL and InternVL reports.
- Leaderboards: OpenVLM (VLMEvalKit), benchlm/llm-stats aggregators (self-reported numbers; treat with caution).

### 8. Tripwires
- A single encoder clearly beats both DINO-style and CLIP-style encoders on their own home benchmarks, ending the SSL vs language-supervision split.
- Video generation models replace discriminative backbones as the standard pretrained vision model.
- Feed-forward reconstruction fully supersedes classical SfM/SLAM in production mapping.

---

## 4. Speech and audio (ASR, TTS, speech-to-speech, music)

### 1. State of play
ASR: open models from Cohere, IBM, NVIDIA and Qwen have caught up with or passed Whisper; the Open ASR Leaderboard's best average English WER is about 5.3–5.4% versus 7.44% for Whisper Large v3 (https://benchmarklist.com/benchmarks/open_asr_leaderboard/, https://rits.shanghai.nyu.edu/ai/cohere-transcribe-2b-open-source-asr-model-takes-1-on-leaderboard/). The winning recipe is a Conformer/speech encoder feeding an LLM decoder, while CTC/TDT decoders remain 10–100x faster at slightly higher error (https://huggingface.co/blog/open-asr-leaderboard). TTS is dominated by codec-token language models, often paired with flow-matching/diffusion acoustic decoders, with 3-second voice cloning now standard (Qwen3-TTS, https://www.alphaxiv.org/abs/2601.15621; Voxtral TTS, https://www.alphaxiv.org/abs/2603.25551). Voice assistants are moving to native speech-to-speech and full-duplex (listen while speaking) models; evaluation now combines reasoning, agentic tool-use and preference (https://artificialanalysis.ai/speech-to-speech). A live debate: cascaded ASR->LLM->TTS (smarter, easier to control) vs end-to-end full-duplex (more natural turn-taking) (https://www.alphaxiv.org/abs/2603.09180). Music: LM-planner + diffusion-transformer hybrids; open ACE-Step 1.5 claims commercial-level quality on consumer GPUs (https://arxiv.org/abs/2602.00744).

### 2. Durable vs moving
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

### 3. Paper ladder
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

### 4. Open problems
- Can a full-duplex end-to-end model match a cascaded system's reasoning and tool use while keeping natural turn-taking (see https://www.alphaxiv.org/abs/2610.17124)?
- How should turn-taking, interruption and backchannel quality be measured so that benchmarks agree with human judgement?
- How to close the gap between English and low-resource languages in ASR/TTS when 1,000+-language models still trail (https://huggingface.co/blog/open-asr-leaderboard)?
- How to detect and watermark cloned voices robustly as 3-second cloning becomes commodity?
- Which audio tokenisation (semantic vs acoustic, frame rate, continuous vs discrete) gives the best speech LLMs?

### 5. Laptop-scale reproductions
- Run Whisper (small/base) and a Parakeet/Canary or Granite-speech model on LibriSpeech test-clean (a few hundred utterances) on CPU/Colab; compute WER and real-time factor. Lesson: the accuracy vs throughput trade-off between LLM decoders and CTC/TDT decoders reported on the leaderboard.
- Encode and decode audio with a neural codec (EnCodec or Mimi) at different numbers of RVQ codebooks; listen and compute a simple quality metric. Lesson: bitrate vs quality, and why audio LMs model codebook hierarchies.
- Zero-shot voice cloning with an open small TTS model (e.g. Qwen3-TTS small variant or F5-TTS) on Colab, then measure speaker similarity with a speaker-embedding model and WER via ASR. Lesson: how TTS is evaluated (intelligibility + similarity) and how easy cloning is.

### 6. Benchmarks and numbers
- Open ASR Leaderboard (English average WER): granite-speech-4.1-2b 5.33%, Cohere Transcribe 5.42%, granite-4.0-1b-speech 5.52%, canary-qwen-2.5b 5.63% (updated May 6 2026) — https://benchmarklist.com/benchmarks/open_asr_leaderboard/; Whisper Large v3 7.44% (Mar 2026) — https://rits.shanghai.nyu.edu/ai/cohere-transcribe-2b-open-source-asr-model-takes-1-on-leaderboard/
- Artificial Analysis Speech-to-Speech Index (reasoning via Big Bench Audio + τ-Voice agentic + arena + task success; latency separate), retrieved Dec 2026: Phonic 1.1 90.1, Grok Voice 3.0 85.5, Gemini 4 Live 84.7, GPT-Live-1 83.3 — https://artificialanalysis.ai/speech-to-speech
- Full-duplex: Full-Duplex-Bench (Mar 2025) — https://www.alphaxiv.org/abs/2503.04721
- TTS: Seed-TTS-eval WER/SIM and TTS arenas (no single best number verified here).
- Music: no consensus leaderboard; ACE-Step 1.5 reports under 2 s per full song on an A100 — https://arxiv.org/abs/2602.00744

### 7. Watch list
- Interspeech 2026 and ICASSP 2026 (e.g. HumDial full-duplex challenge, https://www.alphaxiv.org/abs/2604.21406).
- Hugging Face Open ASR Leaderboard (https://github.com/huggingface/open_asr_leaderboard); Artificial Analysis speech-to-speech and speech-agent arenas.
- Kyutai, NVIDIA NeMo, Qwen audio, Mistral (Voxtral), IBM Granite, OpenAI/Google realtime voice releases.

### 8. Tripwires
- End-to-end full-duplex models clearly beat cascades on agentic voice benchmarks, making the cascade a legacy design.
- A single open multilingual ASR/TTS model reaches near-English quality across hundreds of languages.
- Reliable, robust audio provenance/watermarking becomes standard, or voice-clone detection is shown to be impossible in practice.

---

## 5. Robotics and embodied AI

### 1. State of play
The dominant manipulation recipe is the vision-language-action model (VLA): a pretrained VLM backbone plus an action head, usually flow matching producing action chunks, trained on pooled multi-robot teleoperation data and, increasingly, egocentric human video and simulation; most models are 3–7B parameters, with a sub-1B tier for consumer GPUs (survey, Nov 2026, https://arxiv.org/pdf/2611.18372). Architectures split three ways: monolithic (π0, OpenVLA), dual-system slow-VLM/fast-policy (GR00T), and hierarchical planner + VLA (Gemini Robotics 2 with ER 2, July 2026, https://deepmind.google/blog/gemini-robotics-2-brings-whole-body-intelligence-to-robots/). The big 2025–26 shift is reinforcement learning on top of imitation: π*0.6/RECAP halves failure rates on hard real tasks (https://arxiv.org/abs/2511.14759), and small RL heads on a frozen VLA speed up precise stages up to 3x (https://pi.website/research/rlt). Humanoid whole-body control comes from sim-to-real RL and motion imitation; CoRL 2026's best paper scaled it with a differentiable world model (SuperMimic, https://tech.ifeng.com/c/8xzSPY04jwK). The field disagrees on whether large real-robot data, human video, or world-model/simulation data is the scaling path.

### 2. Durable vs moving
Durable:
- Behaviour cloning with action chunking and expressive (diffusion/flow) action distributions.
- Sim-to-real RL with domain randomisation for locomotion; massively parallel GPU simulation.
- Co-training on web vision-language data plus robot data to transfer semantics (RT-2 lineage).
- Cross-embodiment data pooling (Open X-Embodiment) and the importance of data diversity over volume.
- Real-world evaluation as the final arbiter; simulation scores alone mislead.

Moving:
- From pure imitation to RL post-training of VLAs (π*0.6, Nov 2025; RL token, Mar 2026; SimpleVLA-RL, https://www.alphaxiv.org/abs/2509.09674).
- Hierarchical "embodied reasoning" VLMs orchestrating VLAs over minutes-long tasks (Gemini Robotics 2 / ER 2, Jul 2026).
- Humanoid VLAs and whole-body loco-manipulation (GR00T N1, https://www.alphaxiv.org/abs/2503.14734; Ψ0, https://www.alphaxiv.org/abs/2603.12263).
- World models as data engines and evaluators for policies (section 2; Genie 4 / Runway demos, https://www.deeplearning.ai/the-batch/world-models-become-robot-playgrounds/).
- Benchmarks: LIBERO saturated (97–99%) while perturbation suites show collapse (LIBERO-PRO, https://arxiv.org/pdf/2510.03827); move to distributed real-world evaluation (RoboArena, https://arxiv.org/html/2506.18123v2).
- Big-lab general VLAs (Qwen-VLA unifying manipulation and navigation, https://www.alphaxiv.org/abs/2605.30280).

### 3. Paper ladder
1. Diffusion Policy: Visuomotor Policy Learning via Action Diffusion — Chi et al., 2023, RSS 2023, arXiv 2303.04137, https://arxiv.org/abs/2303.04137 — expressive multimodal action distributions; still a core baseline (read with ACT, Zhao et al., arXiv 2304.13705).
2. RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control — Brohan et al., 2023, CoRL 2023, arXiv 2307.15818, https://arxiv.org/abs/2307.15818 — coined the VLA: actions as tokens of a VLM.
3. Open X-Embodiment: Robotic Learning Datasets and RT-X Models — Open X-Embodiment Collaboration (O'Neill et al.), 2023, ICRA 2024, arXiv 2310.08864, https://arxiv.org/abs/2310.08864 — pooled cross-embodiment data.
4. OpenVLA: An Open-Source Vision-Language-Action Model — Kim et al., 2024, CoRL 2024, arXiv 2406.09246, https://arxiv.org/abs/2406.09246 — the open reference VLA.
5. π0: A Vision-Language-Action Flow Model for General Robot Control — Black et al., 2024, arXiv 2410.24164, https://arxiv.org/abs/2410.24164 — flow-matching action expert on a VLM; set the current template.
6. GR00T N1: An Open Foundation Model for Generalist Humanoid Robots — NVIDIA (Bjorck et al.), 2025, arXiv 2503.14734, https://www.alphaxiv.org/abs/2503.14734 — dual-system humanoid VLA trained on real, human-video and synthetic data.
7. SmolVLA: A Vision-Language-Action Model for Affordable and Efficient Robotics — Shukor et al., 2025, arXiv 2506.01844, https://arxiv.org/abs/2506.01844 — small VLA trained on community LeRobot data; runs on consumer hardware.
8. π*0.6: a VLA That Learns From Experience — Physical Intelligence, 2025, arXiv 2511.14759 (RSS 2026 per https://www.roboticsproceedings.org/rss22/p087.html), https://arxiv.org/abs/2511.14759 — RECAP: advantage-conditioned offline+online RL with corrections; >2x throughput on hard tasks.
9. Gemini Robotics 2 (primary technical write-up) — Google DeepMind, July 30 2026, https://deepmind.google/blog/gemini-robotics-2-brings-whole-body-intelligence-to-robots/ — hierarchical ER-VLM + VLA controlling a full humanoid; reports per-skill success rates (e.g. pick-from-floor 45.7%).
Sim-to-real/humanoid capstone: SuperMimic: Scaling Humanoid Whole-Body Control with One Differentiable World Model — Liao et al. (UC Berkeley), CoRL 2026 Best Paper, https://tech.ifeng.com/c/8xzSPY04jwK [arXiv id not confirmed].

### 4. Open problems
- What is a robot benchmark that resists memorisation and predicts real-world performance (see LIBERO-PRO's collapse to 0% under perturbations)?
- How much can egocentric human video substitute for robot teleoperation data, and what action representation bridges them (https://www.alphaxiv.org/abs/2507.12440)?
- What is the most sample-efficient way to do RL on a large VLA in the real world (advantage conditioning, residual heads, world-model RL)?
- Can a policy evaluated inside a learned world model be ranked the same way as in reality?
- Why does multi-finger dexterity lag (e.g. 32–44% success on several Gemini Robotics 2 dexterous tasks), and is it data, hardware or the model?

### 5. Laptop-scale reproductions
- Diffusion Policy or ACT on the PushT simulation task using Hugging Face LeRobot on a free Colab GPU (state- or image-based, reduced training steps), evaluated in sim. Lesson: why multimodal action distributions and action chunking beat plain regression in behaviour cloning.
- SmolVLA (https://huggingface.co/lerobot/smolvla_base) inference and a short fine-tune on a small LeRobot dataset or LIBERO subset; then perturb object positions/camera to mimic LIBERO-PRO. Lesson: how a VLA is assembled (VLM + flow-matching action expert) and how brittle benchmark success can be.
- Massively parallel RL with MuJoCo Playground's Colab quickstart (https://github.com/google-deepmind/mujoco_playground; paper arXiv 2502.08844, https://arxiv.org/abs/2502.08844): train a locomotion or SO-101 pick-cube policy with domain randomisation on/off. Lesson: sim-to-real RL depends on GPU-parallel simulation and randomisation.

### 6. Benchmarks and numbers
- LIBERO: saturated; reported 97.1% (OpenVLA-OFT), 97.9% (Qwen-VLA), 98.6% (SimVLA) — survey Nov 2026, https://arxiv.org/pdf/2611.18372
- LIBERO-PRO (Oct 2025): >90%-LIBERO models drop to 0% under generalised perturbations; π0.5 retains 0.38 on one goal suite with position changes — https://arxiv.org/pdf/2510.03827. LIBERO-Plus: camera/start-pose changes drop ~95% to <30% (via the survey above).
- SimplerEnv (sim-real correlated evaluation of Google robot/WidowX policies) and CALVIN remain in use; RoboArena for distributed real-world pairwise evaluation — https://arxiv.org/html/2506.18123v2
- Gemini Robotics 2 (Jul 2026): Franka Duo precise insertion 89.6%, kitting 78.9%; Apollo humanoid pick-from-floor 45.7%; dexterous bulb screwing 36% — https://deepmind.google/blog/gemini-robotics-2-brings-whole-body-intelligence-to-robots/
- Physical Intelligence RL token (Mar 2026): ethernet insertion median 66 timesteps vs 146 teleop vs 228 base VLA — https://pi.website/research/rlt

### 7. Watch list
- CoRL 2026 (687 accepted papers; awards above), RSS 2026, ICRA/IROS, plus NeurIPS/ICLR robot-learning tracks.
- Physical Intelligence blog (https://pi.website), Google DeepMind robotics, NVIDIA GEAR (GR00T), Hugging Face LeRobot, Qwen, Figure/1X/Agility/Tesla humanoid updates (mostly non-peer-reviewed).
- VLA surveys (e.g. https://arxiv.org/pdf/2611.18372); RoboArena leaderboard.

### 8. Tripwires
- A VLA trained mostly on human video and/or world-model data matches one trained on large real-robot teleoperation corpora.
- An open, reproducible real-world benchmark becomes accepted and shows clear scaling laws for robot policies.
- Humanoids perform multi-hour, general household tasks with high reliability in unseen homes, shifting the field's focus from capability to deployment and safety.

---

## Biggest changes since mid-2025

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
