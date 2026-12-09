---
id: A07
title: Vision and multimodal perception
leaves_after: [U41]
hours: 105
frontier_cards: [fc-vlm]
as_of: 2026-12-09
---

## Scope
Machines that see: visual representations learned with and without language, dense perception (segmentation, detection, promptable masks), geometry recovered from images, and vision–language models with their evaluation. Its edges: generating images and video belongs to A06; perception inside a robot's control loop to A08; the language model behind a VLM to A01; adversarial inputs to A14.

## What the trunk already gave you
- **U22** (K-SHARE): convolution, translation equivariance, augmentation, residual networks; detection and segmentation met as heads on a shared body.
- **U26** (K-BLANK, K-CACHE): images as patches into a transformer, masked prediction, the contrastive loss read as surprise, linear probes, fine-tuning, low-rank adapters, distillation; joint image–text spaces at use.
- **U41** (K-VEC): a vision encoder joined to a language model, built tiny on captioned Digits.
- **U15** (K-LOOKUP): nearest neighbours, which is kNN evaluation of frozen features. **U17**: principal components for looking at features. **U27**: probes and their pitfalls; distribution shift. **U33**: the slowly updated copy, which returns as the teacher in self-distillation. **U05**: matrices, which are cameras. **U39**: retrieval.

## Bridge units

### B1 · Learning to see without labels · 8 h
1. Invariance through augmented views, and collapse: why pulling two views together can yield a constant (d).
2. Self-distillation: a student matching a slowly averaged teacher, with centring and sharpening against collapse (b on the Digits; U33's slow copy recognised).
3. Frozen-feature evaluation: kNN, linear probe on the global token, dense probe on patch tokens (b).
4. Sigmoid against softmax image–text losses: every pair as its own yes-or-no question, and what that does to batch-size dependence (d; K-SURPRISE recognised).

Exercises:
- Self-distillation with a tiny ViT on the Digits; track kNN accuracy over training; ablate centring and watch for collapse. Atoms I3, X2, V1. `colab-free`. Done when the ablation curve shows collapse, or the reader explains with evidence why it did not.
- Derive the gradient of both losses for one pair; then measure, on Digit–label pairs, how each degrades as batch size shrinks. Atoms D1, X3, I2. `cpu-laptop`. Done when the derivation matches autograd and the batch-size plot carries seeds.

Cards added: self-distillation (DINO family); sigmoid contrastive loss.

### B2 · Dense outputs and prompts · 8 h
1. Masks, boxes, intersection over union, matching predictions to objects, average precision (d, b).
2. From patch features to pixel masks: a light decoder on a frozen encoder (b).
3. Prompts as tokens: a point, box or text embedding attending to image tokens to produce a mask (b tiny).
4. Open vocabulary: label regions by similarity to text embeddings (u).
5. Measuring a vision–language model's use of the image: blind and shuffled-image controls (b).
6. The data engine: a model proposing labels that people correct (m).

Exercises:
- Digit scenes: 32×32 canvases holding several Digits; segment them with a frozen encoder and a light decoder; report mean IoU over seeds. Atoms I1, I5, X4. `colab-free`. Done when mean IoU beats a nearest-colour baseline with intervals that do not overlap.
- A point-prompted mask decoder for the same scenes; plot IoU against the number of prompt points. Atoms I5, X3, V1. `colab-free`. Done when the curve and three failure cases are shown.

Cards added: promptable segmentation; open-vocabulary detection.

### B3 · Geometry from pixels · 8 h
1. The pinhole camera: projection as a matrix in homogeneous coordinates; intrinsics and extrinsics (d; U05 recognised).
2. Two views: the epipolar constraint and triangulation by least squares (d, b).
3. Depth and point maps as per-pixel targets; the scale ambiguity of a single image (d).
4. Reconstruction by optimisation (bundle adjustment as descent on reprojection error, K-DESCENT) against feed-forward prediction (b small, u).

Exercises:
- Lift the Scatter to 3D, render it from two noisy cameras, triangulate, then refine cameras and points by bundle adjustment. Atoms I1, I2, X3. `cpu-laptop`. Done when reprojection error falls to the added noise level and error against noise is plotted.
- Train a small network to predict depth from rendered images of random boxes, scored with a scale-invariant error. Atoms I5, C2, X1. `colab-free`. Done when it beats a constant-depth baseline across three seeds.

Cards added: triangulation; bundle adjustment; feed-forward geometry transformer.

## The ladder (seed, dated)
1. **An Image is Worth 16x16 Words (ViT)** — Dosovitskiy et al., 2021, ICLR, arXiv 2010.11929, https://arxiv.org/abs/2010.11929. Moved (from U22 CNNs): Shape, a transformer on patches with a weaker built-in bet (K-BET); Evidence, it wins only with large pretraining. Ask: What does the CNN assume that ViT does not? Where is the data crossover? What do the position embeddings learn?
2. **Learning Transferable Visual Models From Natural Language Supervision (CLIP)** — Radford et al., 2021, ICML, arXiv 2103.00020, https://arxiv.org/abs/2103.00020. Moved (from supervised classification): Given, web image–caption pairs; Goal, contrastive matching; Evidence, zero-shot transfer. Ask: Why does prompt wording matter? What limits the open vocabulary? Which robustness claim is weakest?
3. **DINOv2** — Oquab et al., 2023, TMLR, arXiv 2304.07193, https://arxiv.org/abs/2304.07193. Moved (from rung 2): Given, curated images without text; Goal, self-distillation plus masked prediction; Evidence, frozen features across many tasks. Ask: What does curation do? Why frozen evaluation? Where does it beat CLIP, and why?
4. **Segment Anything** — Kirillov et al., 2023, ICCV, arXiv 2304.02643, https://arxiv.org/abs/2304.02643. Moved (from fixed-class segmentation): Shape, a mask given a prompt; Given, a data engine of model-proposed labels. Ask: How is ambiguity handled? What does the engine cost and buy? How is zero-shot measured?
5. **Visual Instruction Tuning (LLaVA)** — Liu et al., 2023, NeurIPS, arXiv 2304.08485, https://arxiv.org/abs/2304.08485. Moved (from U41's tiny joined model): Shape, encoder → projector → language model, trained in stages; Given, machine-written instruction data. Ask: Which parts are frozen in each stage? Where did the data come from? What could a model judge miss?
6. **SigLIP 2** — Tschannen et al., 2025, arXiv 2502.14786, https://arxiv.org/abs/2502.14786. Moved (from rung 2): Goal, a sigmoid pairwise loss plus captioning and self-distillation terms; Evidence, dense and localisation tasks as well as zero-shot. Ask: What does each added term fix? Why is it the default VLM encoder? Which trade-off with rung 3 remains?
7. **VGGT: Visual Geometry Grounded Transformer** — Wang et al., 2025, CVPR, arXiv 2503.11651, https://arxiv.org/abs/2503.11651. Moved (from bundle adjustment): Finder, optimisation at use → one forward pass trained before use (K-CACHE); Shape, cameras, depth and point maps together. Ask: What supervision does it need? Where does optimisation still help? Which scenes break it?
8. **DINOv3** — Siméoni et al., 2025, arXiv 2508.10104, https://arxiv.org/abs/2508.10104. Moved (from rung 3): Shape, scaled up; Goal adds a term that keeps patch features sharp during long training. Ask: What degrades without it? Is the gain from scale or from the term? How are dense features evaluated?
9. **SAM 3: Segment Anything with Concepts** — Carion et al., 2025, arXiv 2511.16719, https://arxiv.org/abs/2511.16719. Moved (from rung 4): Given, a noun phrase as prompt instead of a click; Shape, every instance, tracked through video. Ask: How are negatives handled? What makes a concept hard? How is the new benchmark built?
10. **Video Models are Zero-Shot Learners and Reasoners** — Wiedemer et al., 2025, arXiv 2509.20328, https://arxiv.org/abs/2509.20328. Moved (from discriminative encoders): Shape, a video generator prompted to solve perception tasks with no task training; Evidence, a broad set of qualitative and quantitative probes. Ask: What counts as solving? Which controls are missing? What would settle generator against encoder?

## Reproductions
1. **Frozen features, two kinds of supervision** (rungs 3, 6). kNN and linear probes on DINOv2 ViT-S and SigLIP 2 base features: first upscaled Digits (`cpu-laptop`), then CIFAR-10 (`colab-free`). Survives: frozen features are strong, and which supervision wins depends on the task. Lost: rankings on dense tasks at large scale.
2. **Zero-shot by prompt** (rung 2). SigLIP 2 zero-shot classification on CIFAR-10 through Hugging Face transformers, varying prompt templates and class names. `colab-free`. Survives: the open-vocabulary mechanism and its sensitivity to wording. Lost: behaviour on web-scale long-tail concepts.
3. **Geometry in one pass** (rung 7). VGGT on Colab with eight photos of a room, compared with B3's triangulation on matched points; then textureless walls and reflections. `colab-free`. Survives: feed-forward reconstruction works without optimisation and fails where matching has nothing to hold. Lost: large-scene and long-video accuracy.

## Extensions
1. In reproduction 1, replace global kNN with B2's dense probe on Digit scenes. Predict which encoder wins, run, report.
2. In reproduction 2, swap class names for synonyms and for misspellings. Predict the drop for each, run, report.
3. In reproduction 3, reduce the views from eight to two. Predict which outputs degrade first, run, report.

## First projects
1. **How much of a VLM benchmark needs the image?** Open: MMMU-style benchmarks saturate, and grounding is hard to separate from language priors. Run a small open VLM on a benchmark subset with real, blank and shuffled images. Result: the share answerable blind, per question type.
2. **Counting and spatial relations.** Open. Build Digit-scene questions with exact answers ("how many 3s", "left of"); test small VLMs; fine-tune one with LoRA. Result: where errors concentrate and whether fine-tuning transfers to new layouts.
3. **Which encoder knows geometry?** Open: language-supervised encoders lag on dense and geometric tasks. Linear depth probes on patch features of several encoders on an NYU depth subset. Result: a ranking with intervals, and whether it follows the supervision type.
4. **Generator features against encoder features.** Open (rung 10). At matched small compute, probe features from a small diffusion model and from a self-distilled encoder, both trained on CIFAR-10. Result: probe accuracy for each at several layers.
5. **Drift in feed-forward reconstruction.** Open. Run VGGT on video subsequences of rising length; compare camera trajectories against a classical pipeline. Result: the length at which drift exceeds the classical error.

## Watch list
CVPR, ICCV and ECCV best-paper lists (CVPR 2026: https://cvpr.thecvf.com/Conferences/2026/News/Best_Papers). Groups: Meta FAIR (DINO, SAM, Perception Encoder), Google DeepMind (SigLIP), Oxford VGG (VGGT), Qwen-VL and InternVL reports. Leaderboards: OpenVLM through VLMEvalKit (https://www.alphaxiv.org/abs/2407.11691); aggregator sites report self-submitted numbers, so treat them with caution.

## Regeneration notes
Re-research rungs 6–10 and the debates: self-supervised against language-supervised encoders; whether video generators become the general vision model (https://www.alphaxiv.org/abs/2607.09024); spatial reasoning in VLMs. The CVPR 2026 best paper on dynamic scenes (D4RT, Zhang et al.) [arXiv id not confirmed] is a candidate top rung. Tripwires: a single encoder winning on both DINO-style and CLIP-style home benchmarks merges B1 items 2 and 4 into one recipe; video generators replacing discriminative backbones moves B1 toward generative pretraining; feed-forward reconstruction fully replacing classical methods shrinks B3 item 4 to a meet.
