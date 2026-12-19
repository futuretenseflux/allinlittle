# Conventions

## Reader and Bench

Use R01–R24 internally. Refer to chapters by title in prose. The twelve Keys in the strategy are operations. An Atlas card records given data, learned object, objective, update, evidence and the one assumption that moved. Align with the [AI guide](../../../ai/plan/06-builders-guide/conventions.md) when a reader crosses over. AI is never required.

Keep one trace format across the Bench. Record episode, step, observation, sampled action, reward, next observation, termination, truncation, behavior log probability where available, policy version, seed and cost. Never invent a missing propensity. For sequences also keep prompt ID, generated-token mask, EOS, reference scores, grouping and the verifier result. Test with exact enumeration before sampling. A card or module in a spec is a build instruction, not evidence that code exists.

## Write the distinction into the test

**Derive** requires an independent reconstruction with assumptions. **Build** requires working code and a small oracle. **Use** requires choosing a method on a changed case. **Meet** requires a parent idea, a precise difference and a consequence. A reference alone serves only for tools or literature. If a case fails to fit the main argument, attach its distinction to a worked problem or the unit’s final ledger.

## Notation

* At step $t$, observe $o_t$, choose $a_t$, receive $r_t$ and move to $s_{t+1}$. Distinguish underlying state $s_t$ from history. Use $P$ for the kernel, $H$ for horizon, $G_t$ for return, $γ$ for discount, $λ$ for trace mixing. Use a separate multiplier $η$ for a cost constraint.
* Use $π_θ$ for the candidate, $μ$ for behavior, $π_{old}$ for the rollout snapshot and $π_{ref}$ for a regularizing prior. Distinguish every denominator. Use $ρ_t$ for a single-action ratio and explicitly mark products or geometric means.
* Use $V^π,Q^π,A^π$ for values and advantage, $δ_t$ for TD error and $J$ for the maximized objective. Mark sample estimates, frozen targets, stopped gradients, state weighting and terminal conventions. State occupancy normalization before quoting a bound.
* Use $x$ for a prompt, $y$ for the response, $y_t$ for a token, $r_φ$ for a learned reward and $V_ψ$ for a critic. Declare β and the KL direction. Label every reduction by tokens, sequences, prompts or groups. Report group size and the variance divisor.
* Start a derivation with the quantity wanted. Separate the population identity, its finite-sample estimator and the loss passed to autodiff. Name approximations at the line where they enter. Index equations by owner and local number in the working ledger.

## Six checks worth carrying across chapters

A terminal transition and a timeout require different bootstrap decisions. A target with no support cannot be rescued by weighting. Prefix length can silently change a loss denominator. A self-inclusive mean can change a gradient. Clipping need not enforce a KL constraint. An improved verifier score can accompany falling task quality.
