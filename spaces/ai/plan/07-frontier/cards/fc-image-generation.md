---
id: fc-image-generation
title: Diffusion, flow matching and image generation
as_of: '2026-12-09'
review_by: '2027-03-09'
volatility: fast
feeds_units:
- U41
feeds_ascents:
- A06
source: evidence/research/frontier_generative_multimodal_embodied.md
---

# Diffusion, flow matching and image generation

As of 9 December 2026. Review by 9 March 2027. Statements about 2025 or later carry a URL; anything marked [unverified] may not be used to fill a slot.

## State of play
Latent diffusion/flow transformers trained with a flow-matching (rectified-flow) objective remain the workhorse for images; the frontier moved on three fronts. (a) Few-step: a family of "flow map" methods (consistency models, MeanFlow, Align Your Flow, Drifting) now trains one-step generators from scratch with ImageNet-256 FID around 1.5, close to many-step models (https://arxiv.org/abs/2602.04770v1). (b) Latent space: frozen self-supervised encoders (DINOv2/SigLIP) are replacing VAEs as diffusion latents (RAE, ICLR 2026, https://arxiv.org/abs/2510.11690), while another camp argues for dropping latents entirely and generating pixels directly (pixel MeanFlow, https://arxiv.org/abs/2601.22158). (c) Products: the top text-to-image systems are closed models from OpenAI, Google and Microsoft (https://artificialanalysis.ai/text-to-image/arena/leaderboard-text); researchers disagree whether "unified" autoregressive-plus-diffusion multimodal models (one transformer for understanding and generation) beat specialised diffusion generators, and many open unified models appeared in 2025–26 (e.g. https://www.alphaxiv.org/abs/2601.02204).

## Durable vs moving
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

## Paper ladder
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

## Open problems
- Why do one-step models trained from scratch (MeanFlow, Drifting) work, and what is the right theory of their training targets (see moment/Legendre analyses, https://www.alphaxiv.org/abs/2612.02347)?
- Should diffusion operate in VAE latents, semantic-encoder latents, or pixels, and how does the choice interact with model scale and resolution?
- Can a single unified model match specialised generators on both understanding and generation, or is there a real trade-off?
- How to evaluate text-to-image beyond FID and arenas (compositionality, counting, text rendering) with metrics that track human judgement?
- How to do reliable reward/RL fine-tuning of image generators without reward hacking or diversity collapse?

## Laptop-scale reproductions
- 2D flow matching vs diffusion on toy distributions (two moons / checkerboard) with a small MLP on CPU, comparing straight vs curved trajectories and steps needed. Lesson: flow matching is regression on a velocity field; rectification straightens paths so fewer steps suffice. Reference code: Meta's `flow_matching` library (Lipman et al., "Flow Matching Guide and Code", arXiv 2412.06264, https://arxiv.org/abs/2412.06264).
- MeanFlow on MNIST/CIFAR-10 at small scale on a free Colab GPU: train a tiny U-Net with the MeanFlow identity and compare 1-step vs 1-step of a plain flow-matching model. Lesson: the average-velocity target enables one-step sampling without distillation (paper: https://arxiv.org/abs/2505.13447v1).
- Classifier-free guidance sweep with a small pretrained model (e.g. a DiT-XL/2 or small SD checkpoint via diffusers on Colab): vary guidance scale and steps, compute FID on a few thousand samples with clean-fid. Lesson: the guidance fidelity/diversity trade-off and how sensitive FID is to sample count.

## Benchmarks and numbers
- ImageNet 256x256 class-conditional FID-50K:
  - Representation autoencoder DiT: 1.51 without guidance, 1.13 with guidance (Oct 2025) — https://arxiv.org/abs/2510.11690
  - One-step (1 NFE): MeanFlow 3.43 (May 2025) — https://arxiv.org/abs/2505.13447v1; Drifting 1.54 latent / 1.61 pixel (Feb 2026) — https://arxiv.org/abs/2602.04770v1; pixel MeanFlow 2.22 latent-free (Jan 2026) — https://arxiv.org/abs/2601.22158
  - Few-step: a Sept 2026 ByteDance preprint reports FID 1.11 with an end-to-end latent-rollout method — https://www.alphaxiv.org/abs/2609.32376 (number from title only; not independently checked)
- Text-to-image human preference: Artificial Analysis Image Arena (fetched Dec 2026) led by GPT Image 2.6 (Elo 1265), with Nano Banana 3, MAI-Image-2.7 and FLUX 3.1 in the top 8 — https://artificialanalysis.ai/text-to-image/arena/leaderboard-text. LMArena text-to-image leaderboard: https://lmarena.ai/leaderboard/text-to-image
- Compositional benchmarks commonly reported: GenEval, DPG-Bench, T2I-CompBench (no single current best number verified here).

## Watch list
- arXiv cs.CV / cs.LG; alphaXiv trending; NeurIPS/ICLR/ICML/CVPR orals.
- Kaiming He / MIT and Saining Xie / NYU groups (MeanFlow, Drifting, pMF, RAE lineage); NVIDIA Toronto (Align Your Flow, https://research.nvidia.com/labs/toronto-ai/AlignYourFlow).
- Artificial Analysis and LMArena image leaderboards; Black Forest Labs, Google DeepMind, OpenAI, ByteDance Seed and Qwen tech reports.
- Sander Dieleman's blog and the CMU ML blog for explainers (e.g. https://www.cs.cmu.edu/~csd-phd-blog/2026/mean-flows/).

## Tripwires
- One-step generators trained from scratch clearly beat the best multi-step diffusion at scale on text-to-image (not just ImageNet), making "iterative denoising at inference" a historical detail.
- Autoregressive/unified multimodal LLMs become the open-source state of the art for image generation, displacing standalone diffusion transformers.
- Latent-free (pixel) generation becomes standard, removing the VAE from the pipeline.

## Refresh queries
Run each with the current year, then visit the watch list above and this year's accepted-paper lists for the venues named there.
- "one-step image generation {year}"
- "flow matching {year}"
- "diffusion transformer {year}"
- "autoregressive image generation {year}"
- "ImageNet FID state of the art {year}"
