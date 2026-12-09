---
id: fc-vlm
title: Vision and vision-language models
as_of: '2026-12-09'
review_by: '2027-06-07'
volatility: medium
feeds_units:
- U41
feeds_ascents:
- A07
source: evidence/research/frontier_generative_multimodal_embodied.md
---

# Vision and vision-language models

As of 9 December 2026. Review by 7 June 2027. Statements about 2025 or later carry a URL; anything marked [unverified] may not be used to fill a slot.

## State of play
Three families of encoders dominate: self-supervised (DINOv3, Aug 2025, trained at 7B scale with a fix for dense-feature degradation, https://arxiv.org/abs/2508.10104), language-supervised (SigLIP 2, Feb 2025, https://arxiv.org/abs/2502.14786) and agglomerative models distilled from several teachers (e.g. https://www.alphaxiv.org/abs/2512.20157). VLMs are a vision encoder plus an LLM, and general frontier LLMs (GPT, Gemini, Qwen, Kimi) now lead VLM benchmarks; MMMU-Pro is near saturation at ~84–86% (https://www.benchlm.ai/benchmarks/mmmuPro). Promptable perception moved from clicks to concepts: SAM 3 detects, segments and tracks every instance of a noun phrase in images and video (https://arxiv.org/abs/2511.16719). 3D went feed-forward: VGGT predicts cameras, depth and point maps in one pass (https://arxiv.org/abs/2503.11651), and CVPR 2026's best paper (D4RT) does the same for dynamic 4D scenes (https://cvpr.thecvf.com/Conferences/2026/News/Best_Papers). An open debate: whether video generators will become the general vision model (https://www.alphaxiv.org/abs/2607.09024) or discriminative encoders stay central.

## Durable vs moving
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

## Paper ladder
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

## Open problems
- Why do language-supervised encoders still lag SSL encoders on dense/geometric tasks, and can one encoder be best at both?
- How do we evaluate VLM visual grounding separately from language priors, now that MMMU-style benchmarks saturate?
- Can VLMs do reliable spatial reasoning (counting, metric distances, 3D relations), and does training on 3D reconstruction help?
- Does generative pretraining (video models) produce better general vision features than discriminative SSL at equal compute?
- How to extend feed-forward 3D reconstruction to large, dynamic, long-video scenes without drift?

## Laptop-scale reproductions
- Frozen-feature kNN/linear probe on CIFAR-10 or a small fine-grained dataset with DINOv2/DINOv3 ViT-S vs CLIP/SigLIP 2 base on a laptop CPU or Colab. Lesson: SSL vs language supervision trade-off, and that frozen features are strong.
- Zero-shot classification with SigLIP 2 via Hugging Face transformers, varying prompt templates. Lesson: prompt sensitivity and the open-vocabulary mechanism of contrastive models.
- VGGT or SAM 3 inference on Colab (a handful of photos of a room for VGGT; a few noun-phrase prompts on video frames for SAM 3; code linked from the papers above). Lesson: feed-forward geometry and concept prompts, and where they fail (textureless surfaces, rare concepts).

## Benchmarks and numbers
- MMMU-Pro (lab-reported, Dec 8 2026): top scores 83–85.5%, top three within 1.6 points; flagged as nearing saturation — https://www.benchlm.ai/benchmarks/mmmuPro
- MMMU: top self-reported score 86.0% (Qwen3.6 Plus), page retrieved Oct 2026 — https://llm-stats.com/benchmarks/mmmu
- Frozen-encoder benchmarks: ImageNet linear probe, ADE20K segmentation, NYU depth (see DINOv3 report, https://arxiv.org/abs/2508.10104, for current numbers).
- Segmentation: SA-Co benchmark introduced with SAM 3 (https://arxiv.org/abs/2511.16719); COCO/LVIS for detection.
- Lab-run VLM evaluation toolkit: VLMEvalKit / OpenVLM leaderboard (https://www.alphaxiv.org/abs/2407.11691).

## Watch list
- CVPR / ICCV / ECCV best-paper lists (CVPR 2026: https://cvpr.thecvf.com/Conferences/2026/News/Best_Papers); ECCV 2026 proceedings.
- Meta FAIR / Meta Superintelligence Labs (DINO, SAM, Perception Encoder), Google DeepMind (SigLIP, D4RT), Oxford VGG (VGGT), Qwen-VL and InternVL reports.
- Leaderboards: OpenVLM (VLMEvalKit), benchlm/llm-stats aggregators (self-reported numbers; treat with caution).

## Tripwires
- A single encoder clearly beats both DINO-style and CLIP-style encoders on their own home benchmarks, ending the SSL vs language-supervision split.
- Video generation models replace discriminative backbones as the standard pretrained vision model.
- Feed-forward reconstruction fully supersedes classical SfM/SLAM in production mapping.

## Refresh queries
Run each with the current year, then visit the watch list above and this year's accepted-paper lists for the venues named there.
- "vision-language model {year}"
- "self-supervised vision foundation model {year}"
- "segmentation foundation model {year}"
- "feed-forward 3D reconstruction {year}"
