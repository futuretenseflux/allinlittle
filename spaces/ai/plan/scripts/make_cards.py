#!/usr/bin/env python3
"""Split the dated research files in evidence/research/ into frontier cards in 07-frontier/cards/.

    python3 scripts/make_cards.py

Lossless: each card body is the research section verbatim, with front matter added and a
"Refresh queries" section appended. `feeds_units` and `feeds_ascents` are computed from the
unit and Ascent front matter, so rerun this after specs change.
"""
import datetime, glob, os, re
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
AS_OF = datetime.date(2026, 12, 9)
DAYS = {"fast": 90, "medium": 180, "slow": 365}

# (research file, section number) -> (card id, title, volatility, refresh keywords)
CARDS = {
 ("frontier_llm_core.md", 1): ("fc-llm-architecture", "LLM architectures and pretraining", "fast",
    ["open-weight LLM architecture", "attention variant long context", "mixture of experts LLM", "scaling laws language model", "tokenizer-free byte-level language model"]),
 ("frontier_llm_core.md", 2): ("fc-post-training", "Post-training of language models", "fast",
    ["LLM post-training reinforcement learning", "preference optimization DPO successor", "synthetic data fine-tuning LLM", "on-policy distillation LLM"]),
 ("frontier_llm_core.md", 3): ("fc-reasoning", "Reasoning models and test-time compute", "fast",
    ["reasoning model test-time compute scaling", "chain of thought faithfulness", "LLM verification self-checking", "IMO AI result"]),
 ("frontier_llm_core.md", 4): ("fc-llm-efficiency", "Efficiency, open-weight and small language models", "fast",
    ["small language model laptop", "LLM quantization", "open-weight model release", "inference serving speculative decoding"]),
 ("frontier_llm_core.md", 5): ("fc-llm-eval", "Evaluation of language models", "fast",
    ["LLM benchmark saturation contamination", "LLM-as-judge validity", "capability evaluation benchmark new", "METR time horizon"]),
 ("frontier_agents.md", 1): ("fc-agents", "LLM agents: loop, planning, memory, context", "fast",
    ["LLM agent long-horizon", "context engineering agents", "agent memory architecture", "agent harness design"]),
 ("frontier_agents.md", 2): ("fc-tools-protocols", "Tool use, protocols and retrieval", "fast",
    ["Model Context Protocol specification update", "agent-to-agent protocol", "function calling benchmark", "retrieval-augmented generation survey"]),
 ("frontier_agents.md", 3): ("fc-coding-agents", "Coding and computer-use agents", "fast",
    ["coding agent benchmark", "SWE-bench successor", "computer use agent OSWorld", "software engineering agent study"]),
 ("frontier_agents.md", 4): ("fc-multi-agent", "Multi-agent LLM systems and orchestration", "fast",
    ["multi-agent LLM system evaluation", "orchestrator subagents", "multi-agent failure modes"]),
 ("frontier_agents.md", 5): ("fc-agent-eval-security", "Agent evaluation and security", "fast",
    ["agent benchmark time horizon", "prompt injection defense agents", "agent sandboxing", "agent evaluation validity"]),
 ("frontier_generative_multimodal_embodied.md", 1): ("fc-image-generation", "Diffusion, flow matching and image generation", "fast",
    ["one-step image generation", "flow matching", "diffusion transformer", "autoregressive image generation", "ImageNet FID state of the art"]),
 ("frontier_generative_multimodal_embodied.md", 2): ("fc-video-world-models", "Video generation and world models", "fast",
    ["video generation model", "interactive world model", "world model benchmark"]),
 ("frontier_generative_multimodal_embodied.md", 3): ("fc-vlm", "Vision and vision-language models", "medium",
    ["vision-language model", "self-supervised vision foundation model", "segmentation foundation model", "feed-forward 3D reconstruction"]),
 ("frontier_generative_multimodal_embodied.md", 4): ("fc-speech", "Speech and audio", "medium",
    ["open ASR leaderboard", "speech-to-speech model", "text-to-speech model", "music generation model"]),
 ("frontier_generative_multimodal_embodied.md", 5): ("fc-robotics", "Robotics and embodied AI", "fast",
    ["vision-language-action model", "robot foundation model", "real-world robot reinforcement learning", "humanoid robot learning"]),
 ("frontier_rl.md", 1): ("fc-deep-rl", "Deep reinforcement learning", "medium",
    ["scaling reinforcement learning", "deep RL benchmark", "RLC best paper", "value-based RL scaling"]),
 ("frontier_rl.md", 2): ("fc-model-based-rl", "Model-based RL and planning with learned models", "medium",
    ["Dreamer world model agent", "model-based reinforcement learning", "planning learned model"]),
 ("frontier_rl.md", 3): ("fc-offline-imitation", "Offline RL, imitation and generalist agents", "medium",
    ["offline reinforcement learning", "imitation learning at scale", "generalist agent"]),
 ("frontier_rl.md", 4): ("fc-rl-for-llms", "RL applied to language models", "fast",
    ["reinforcement learning verifiable rewards LLM", "RL environments for LLM", "reward hacking language model", "agentic RL fine-tuning"]),
 ("frontier_rl.md", 5): ("fc-multi-agent-rl", "Multi-agent RL, games, open-endedness", "medium",
    ["multi-agent reinforcement learning", "self-play", "open-endedness", "LLM-guided evolutionary search"]),
 ("frontier_interp_safety_eval.md", 1): ("fc-interp", "Mechanistic interpretability", "fast",
    ["mechanistic interpretability", "sparse autoencoder critique", "attribution graph circuit tracing", "transcoder features", "interpretability arithmetic addition LLM"]),
 ("frontier_interp_safety_eval.md", 2): ("fc-alignment", "Alignment and safety research", "fast",
    ["alignment faking", "scheming evaluation", "AI control", "chain-of-thought monitoring", "frontier safety framework"]),
 ("frontier_interp_safety_eval.md", 3): ("fc-robustness-security", "Robustness and security", "fast",
    ["jailbreak defense adaptive attack", "prompt injection", "data poisoning LLM", "adversarial robustness benchmark", "calibration uncertainty LLM"]),
 ("frontier_interp_safety_eval.md", 4): ("fc-trustworthy-governance", "Trustworthy ML and governance", "medium",
    ["EU AI Act implementation", "AI regulation", "differential privacy LLM", "machine unlearning", "watermarking", "memorisation copyright ruling"]),
 ("frontier_interp_safety_eval.md", 5): ("fc-eval-methodology", "Evaluation science and research methodology", "slow",
    ["statistical rigor machine learning evaluation", "benchmark design validity", "reproducibility machine learning"]),
 ("frontier_theory_prob_structured.md", 1): ("fc-dl-theory", "Theory of deep learning", "slow",
    ["deep learning theory generalization", "grokking theory", "in-context learning theory", "feature learning theory", "singular learning theory"]),
 ("frontier_theory_prob_structured.md", 2): ("fc-probabilistic", "Probabilistic ML and Bayesian methods", "slow",
    ["variational inference", "simulation-based inference", "conformal prediction", "Bayesian deep learning", "Gaussian process scalable"]),
 ("frontier_theory_prob_structured.md", 3): ("fc-causality", "Causality and causal representation learning", "slow",
    ["causal representation learning", "causal discovery foundation model", "in-context causal inference"]),
 ("frontier_theory_prob_structured.md", 4): ("fc-graph-geometric", "Graph and geometric deep learning", "medium",
    ["graph foundation model", "graph transformer vs GNN", "equivariant neural network", "interatomic potential learned symmetry"]),
 ("frontier_theory_prob_structured.md", 5): ("fc-tabular-timeseries-recsys", "Tabular data, time series and recommenders", "medium",
    ["tabular foundation model", "TabArena leaderboard", "time series foundation model", "GIFT-Eval", "generative recommender"]),
 ("frontier_theory_prob_structured.md", 6): ("fc-continual-meta", "Continual learning, meta-learning, few-shot", "medium",
    ["continual learning LLM", "catastrophic forgetting fine-tuning", "meta-learning"]),
 ("frontier_science_reasoning_classical_systems.md", 1): ("fc-ai-science", "AI for science", "fast",
    ["protein design model", "AI scientist system", "weather foundation model", "materials discovery model"]),
 ("frontier_science_reasoning_classical_systems.md", 2): ("fc-automated-math", "Automated mathematics and formal reasoning", "fast",
    ["Lean theorem proving LLM", "autoformalization", "AI open problem mathematics", "PutnamBench"]),
 ("frontier_science_reasoning_classical_systems.md", 3): ("fc-neurosymbolic", "Neuro-symbolic AI and program synthesis", "fast",
    ["ARC-AGI", "program synthesis LLM", "neuro-symbolic"]),
 ("frontier_science_reasoning_classical_systems.md", 4): ("fc-classical-ai-today", "Classical AI today: planning, SAT/SMT, knowledge representation", "slow",
    ["automated planning LLM", "SAT competition", "SMT solver", "knowledge graph LLM"]),
 ("frontier_science_reasoning_classical_systems.md", 5): ("fc-systems-compute", "ML systems and compute", "fast",
    ["AI accelerator", "low-precision training", "distributed training LLM", "AI compute energy trend", "inference serving"]),
 ("frontier_science_reasoning_classical_systems.md", 6): ("fc-alt-paradigms", "Alternative paradigms", "medium",
    ["JEPA world model", "energy-based model", "neuromorphic spiking", "state-space model", "biologically plausible learning"]),
}

def fm_of(path):
    try:
        return yaml.safe_load(open(path, encoding="utf-8").read().split("---", 2)[1])
    except Exception:
        return {}

feeds_u, feeds_a = {}, {}
for p in glob.glob("04-units/[PU]*.md"):
    fm = fm_of(p)
    for c in (fm.get("frontier_cards") or []): feeds_u.setdefault(c, []).append(fm["id"])
for p in glob.glob("05-ascents/A*.md"):
    fm = fm_of(p)
    for c in (fm.get("frontier_cards") or []): feeds_a.setdefault(c, []).append(fm["id"])

os.makedirs("07-frontier/cards", exist_ok=True)
changes, made = [], 0
for src in sorted({k[0] for k in CARDS}):
    path = os.path.join("evidence/research", src)
    if not os.path.exists(path):
        print("missing", src); continue
    text = open(path, encoding="utf-8").read()
    parts = re.split(r"^## ", text, flags=re.M)
    for part in parts[1:]:
        head, _, body = part.partition("\n")
        m = re.match(r"(\d+)\.\s", head)
        if not m:
            if head.lower().startswith("biggest changes"):
                changes.append(f"## From `{src}`\n{body.strip()}\n")
            continue
        key = (src, int(m.group(1)))
        if key not in CARDS: print("unmapped section", key); continue
        cid, title, vol, kws = CARDS[key]
        body = re.sub(r"\n---\s*$", "\n", body.strip() + "\n")
        body = re.sub(r"^### (\d+\.\s*)?", "## ", body, flags=re.M)      # promote sub-headings, drop numbering
        review = AS_OF + datetime.timedelta(days=DAYS[vol])
        fm = dict(id=cid, title=title, as_of=str(AS_OF), review_by=str(review), volatility=vol,
                  feeds_units=sorted(feeds_u.get(cid, [])), feeds_ascents=sorted(feeds_a.get(cid, [])),
                  source=f"evidence/research/{src}")
        refresh = "\n".join(f'- "{k} {{year}}"' for k in kws)
        out = ("---\n" + yaml.safe_dump(fm, sort_keys=False, allow_unicode=True) + "---\n\n"
               f"# {title}\n\nAs of {AS_OF:%-d %B %Y}. Review by {review:%-d %B %Y}. "
               "Statements about 2025 or later carry a URL; anything marked [unverified] may not be used to fill a slot.\n\n"
               + body.strip() + "\n\n## Refresh queries\n"
               "Run each with the current year, then visit the watch list above and this year's accepted-paper lists for the venues named there.\n"
               + refresh + "\n")
        open(f"07-frontier/cards/{cid}.md", "w", encoding="utf-8").write(out); made += 1
open("07-frontier/changes-since-mid-2025.md", "w", encoding="utf-8").write(
    "# Biggest changes since mid-2025\n\nCollected from the seven research files on 9 December 2026. "
    "This is the list to read first when judging whether a durable unit needs attention.\n\n" + "\n".join(changes))
if not os.path.exists("07-frontier/changelog.md"):
    open("07-frontier/changelog.md", "w", encoding="utf-8").write(
        "# Frontier changelog\n\nOne line per card refresh: date · card · change classes · what was propagated.\n\n"
        "- 2026-12-09 · all cards · created from research at plan date · nothing to propagate\n")
print(made, "cards written")
