---
id: A06
title: "Generative media: diffusion, flows, video, audio"
leaves_after: [U30, U41]
hours: 110
frontier_cards: [fc-image-generation, fc-video-world-models, fc-speech]
as_of: 2026-12-09
---

## Scope
Making images, video and sound: diffusion and flow models, few-step generation, the latent spaces and tokenisers generation happens in, frame-by-frame and interactive video, speech recognition and synthesis, and music. Its edges: video world models used to train controllers belong to A05 and A08; vision encoders and vision–language models to A07; the language side of unified models to A01.

## What the trunk already gave you
- **U28** (K-HIDDEN): autoencoders, the VAE from the U17 bound, the reparameterisation and score-function estimators.
- **U29** (K-RIVAL): GANs on the Scatter, invertible flows, energy and score, Langevin sampling; likelihood, sample statistics and coverage met at use.
- **U30**: diffusion built; the objective reached as a bound and as score matching; Euler steps on the ODE; guidance; flow matching built; latent diffusion and cross-attention at use; few-step distillation at use; discrete diffusion met. The core of this Ascent is already in hand.
- **U26** (K-BLANK): patches into a transformer, contrastive pairs, distillation. **U24–U25**: the transformer, sampling, the key–value cache that autoregressive video and audio reuse.
- **U36**: compounding error, which returns here as drift in long generations. **U11**: edit distance, which is word error rate. **U37** (K-SCALE): counting cost. **U41**: images and audio as tokens; one speech exercise at use.

## Bridge units

### B1 · Fewer steps · 8 h
1. Path curvature: straight paths need few Euler steps; rectifying a flow by retraining on its own pairs (d, b on the Scatter).
2. Consistency: a network that maps any point on a path to its end, and the self-consistency target (d, b).
3. Flow maps: learning the jump between two noise levels instead of the instantaneous velocity (d, b on the Scatter).
4. Measuring samples: Fréchet distance in a feature space, its bias at small sample counts, precision and recall for generators (b on the Digits).

Exercises:
- Train flow matching on two moons, then rectify once and twice; plot sample quality against step count for each. Atoms I2, X3, V1. `cpu-laptop`. Done when the plot shows how many steps each version needs to reach the one-hundred-step quality.
- Compute the Fréchet distance between two disjoint halves of the real Digits at sample sizes from 100 to 850, using a small classifier's features. Atoms G4, X6, D6. `cpu-laptop`. Done when the reader can state the sample size below which a reported difference is noise.

Cards added: rectified flow; consistency model; flow map.

### B2 · Where generation happens: latents, tokens and denoisers · 8 h
1. Autoencoders for generation: compression against reconstruction, and why perceptual and adversarial losses are added (u).
2. Vector quantisation, then residual quantisation, where each codebook encodes what the last one missed (d, b).
3. A transformer denoiser on patches, conditioned by scales and shifts predicted from time and label (b on the Digits).
4. Choosing the latent: reconstruction-oriented against semantic latents, trading ease of generation for detail kept (u).

Exercises:
- Residual quantisation on the Digits: reconstruction error and bits per image against the number of codebooks. Atoms I2, X3, D6. `cpu-laptop`. Done when the curve and the bitrate of each point are plotted.
- A small diffusion transformer on Digits pixels and on a B2 latent, compared by B1's distance. Atoms I5, X1, S2. `colab-free`. Done when the comparison carries seeds and an interval.

Cards added: residual vector quantiser; diffusion transformer.

### B3 · Time: video and sound · 9 h
1. Video as spacetime patches; full against factorised attention, with the cost of each counted (d).
2. Generating frames in order: teacher forcing, exposure bias as U36's compounding error, training on one's own rollouts, a separate noise level per frame (b on moving Digits).
3. Sound as a signal: sampling rate, short-time Fourier transform, mel spectrogram (b).
4. Speech as tokens: semantic tokens from self-supervised features and acoustic tokens from a codec, with a language model over both (u).
5. Judging speech systems: word error rate (U11's edit distance), speaker similarity, real-time factor (b).

Exercises:
- On sequences of a Digit sliding across a 16×16 canvas, train a per-frame denoiser with teacher forcing and with own-rollout training; measure drift over 32 frames. Atoms X1, X5, I5. `colab-free`. Done when drift against frame index is plotted for both, over three seeds.
- Build mel spectrograms and a word-error-rate function from scratch; check both against a library. Atoms I1, I5, G2. `cpu-laptop`. Done when both match the library on ten test cases.

Cards added: video diffusion; autoregressive video diffusion; codec language-model speech synthesis.

## The ladder (seed, dated)
1. **High-Resolution Image Synthesis with Latent Diffusion Models** — Rombach et al., 2022, CVPR, arXiv 2112.10752, https://arxiv.org/abs/2112.10752. Moved (from U30 pixel diffusion): Shape, the denoiser works in a separately trained autoencoder's latent; text enters by cross-attention. Ask: What does the autoencoder decide that the denoiser cannot undo? Where does the compute saving come from? How is the compression factor chosen?
2. **Flow Matching for Generative Modeling** — Lipman et al., 2023, ICLR, arXiv 2210.02747, https://arxiv.org/abs/2210.02747 (read with Rectified Flow, arXiv 2209.03003). Moved (from score matching): Goal, regress a velocity along a chosen path; Finder, no simulation during training. Ask: Why is the conditional target enough? Which paths are allowed? How does diffusion appear as a special case?
3. **Scalable Diffusion Models with Transformers (DiT)** — Peebles & Xie, 2023, ICCV, arXiv 2212.09748, https://arxiv.org/abs/2212.09748. Moved (from U-Net denoisers): Shape, a transformer over latent patches with adaptive-norm conditioning; Evidence, quality improving smoothly with compute (K-SCALE). Ask: Which conditioning variant won? Why patches of latents? What is held fixed in the scaling plots?
4. **Consistency Models** — Song et al., 2023, ICML, arXiv 2303.01469, https://arxiv.org/abs/2303.01469. Moved (from rung 2): Shape, a map from any point on the path to its end; Finder at use, one or few steps. Ask: Distillation against training from scratch? What enforces consistency? What is lost at one step?
5. **Video Diffusion Models** — Ho et al., 2022, NeurIPS, arXiv 2204.03458, https://arxiv.org/abs/2204.03458. Moved (from image diffusion): Given, videos with images; Shape, a space-time factorised network. Ask: Why train on images too? How are longer videos made? What does the factorisation give up?
6. **Robust Speech Recognition via Large-Scale Weak Supervision (Whisper)** — Radford et al., 2022, ICML 2023, arXiv 2212.04356, https://arxiv.org/abs/2212.04356. Moved (from self-supervised pretraining then fine-tuning, wav2vec 2.0): Given, large noisy web transcripts; Evidence, zero-shot robustness across datasets. Ask: Why weak labels over clean ones? How is robustness measured? What do the failure cases share?
7. **Neural Codec Language Models are Zero-Shot TTS Synthesizers (VALL-E)** — Wang et al., 2023, arXiv 2301.02111, https://arxiv.org/abs/2301.02111. Moved (from spectrogram regression): Shape, speech as codec tokens generated by a language model; Given, a short prompt recording of the voice. Ask: Why autoregressive on the first codebook only? How is similarity scored? What risks follow from cloning this easy?
8. **Mean Flows for One-step Generative Modeling** — Geng et al., 2025, NeurIPS, arXiv 2505.13447, https://arxiv.org/abs/2505.13447v1. Moved (from rung 4): Goal, the average velocity over an interval, tied to the instantaneous one by an identity; no teacher. Ask: Derive the identity. Why does it allow one step? What does training cost against plain flow matching?
9. **Self Forcing** — Huang et al., 2025, NeurIPS, arXiv 2506.08009, https://arxiv.org/abs/2506.08009. Moved (from rung 5): Given, the model's own generated frames replace ground truth during training; Finder, causal generation with a key–value cache. Ask: Which train–test gap is closed? What loss scores a whole rollout? What still drifts?
10. **Generative Modeling via Drifting** — Deng et al., 2026, NeurIPS, arXiv 2602.04770, https://arxiv.org/abs/2602.04770v1. Moved (from rung 8): Finder, the iteration moves from use time into training (K-CACHE); Shape, a one-step generator. Ask: What drifts, and toward what? Why does it work in pixels and latents alike? What theory is missing?

## Reproductions
1. **Straight paths and one step on the Scatter** (rungs 2, 8). Diffusion, flow matching, rectified flow and an average-velocity model, each a small MLP on two moons and a spiral; sample quality against steps by a sliced Wasserstein distance. `cpu-laptop`. Survives: straighter paths and interval targets cut the steps needed. Lost: whether one step matches many at image dimension.
2. **One-step MeanFlow on handwritten digits** (rung 8). A tiny U-Net on MNIST, MeanFlow at one step against flow matching at one and at fifty steps; reference code from Meta's flow-matching library (arXiv 2412.06264). `colab-free`. Survives: the average-velocity target makes one-step sampling usable without distillation. Lost: the reported ImageNet numbers, which live on the card.
3. **What codec tokens carry** (rung 7). EnCodec or Mimi at one to eight codebooks on LibriSpeech test-clean clips; word error rate by Whisper small and speaker similarity by a speaker-embedding model. `colab-free`. Survives: which codebooks carry words and which carry voice, the split VALL-E's design rests on. Lost: synthesis quality of a trained codec language model.

## Extensions
1. In reproduction 1, replace the straight interpolation path with a cosine schedule. Predict the steps needed, run, report.
2. In reproduction 2, halve the network's width. Predict whether the one-step gap to fifty steps widens, run, report.
3. In reproduction 3, use a non-English subset of FLEURS. Predict whether intelligibility needs more codebooks, run, report.

## First projects
1. **Which latent, at small scale?** Open: semantic-encoder latents (arXiv 2510.11690) against VAE latents against pixels (arXiv 2601.22158). On CIFAR-10, diffuse in pixels, a small VAE latent and frozen DINOv2-small features with a trained decoder. Result: quality against compute for each.
2. **When do one-step methods fail?** Open: there is no settled theory. On the Scatter, vary the number and separation of modes; train consistency and average-velocity models. Result: a map of where one step breaks.
3. **Memory against drift in streaming video.** Open for interactive world models. In a moving-Digits world where scenes are revisited, compare context lengths and a simple memory store. Result: consistency on revisit against cost.
4. **Does a physics metric track physics?** Open. Generate bouncing-ball videos from a simulator the reader writes, train a small video model, and test whether automatic scores separate correct from plausible-looking motion. Result: rank agreement with ground-truth physics error.
5. **Reward fine-tuning without collapse.** Open. Fine-tune a Digits generator toward a classifier's reward with and without a KL penalty; track diversity. Result: the reward–diversity frontier.
6. **Speech recognition beyond English.** Open. Evaluate two open ASR models on several FLEURS languages, then LoRA-tune one on an hour of a low-resource language. Result: the gap and how much an hour closes.

## Watch list
arXiv cs.CV, cs.LG, cs.SD and eess.AS; NeurIPS, ICLR, ICML and CVPR orals; Interspeech and ICASSP. Groups: Kaiming He (MIT) and Saining Xie (NYU), NVIDIA Toronto, Kyutai, Wan and Qwen teams. Arenas: Artificial Analysis image, video and speech-to-speech; LMArena; Hugging Face Open ASR Leaderboard (https://github.com/huggingface/open_asr_leaderboard). Explainers: Sander Dieleman's blog. Survey: interactive generative video, https://www.alphaxiv.org/abs/2504.21853.

## Regeneration notes
Re-research rungs 8–10 and the open questions: one-step against many-step at text-to-image scale; semantic, VAE or pixel latents; unified autoregressive-plus-diffusion models; cascaded against full-duplex speech. Tripwires: one-step generators beating multi-step at text-to-image scale shrinks the iterative-sampling material and grows B1; pixel generation becoming standard makes B2 items 1 and 4 historical; unified multimodal language models displacing diffusion transformers adds a bridge item on autoregressive image tokens; full-duplex models beating cascades adds turn-taking to B3. Author names for the spoken-language-model survey and Open ASR Leaderboard paper are [unverified]. The ByteDance few-step number on alphaXiv (2609.32376) was not checked.
