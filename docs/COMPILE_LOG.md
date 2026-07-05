# PAW Compile Log

Every compile we ran. Compilation happens on the PAW **server** (their 4B
compiler); the SDK/HTTP call is just the client. All compiles were **keyless**
(anonymous, rate-limited). Runtime inference is local (llama.cpp).

Date: 2026-07-04.

## Spec A (2-class) -- used for compiles #1, #2, #3
> Classify a landlord's reply to a repair request as either "commit" (they agree
> to fix it and give a real timeframe) or "deflect" (they acknowledge but stall,
> shift blame, or make it the tenant's problem). Vague reassurance with no action
> is "deflect".

| # | compiler | interpreter | program id | via |
|---|----------|-------------|------------|-----|
| 1 | paw-4b-gpt2          | gpt2 124M  | `0c47bf7ce7926eb8e1bf` | website (browser compile) |
| 2 | paw-4b-qwen3-0.6b    | Qwen3-0.6B | `d0d32e56dd072be694bd` | SDK `paw.compile()` |
| 3 | paw-ft-bs48-20260530 | Qwen3-0.6B | `3b9ea9321333b0351a8a` | direct POST /api/v1/compile (300s timeout) |

## Spec B (3-class, adds "unsure") -- used for compile #4 (Option A)
> Classify a landlord's reply to a repair request as "commit" (they agree to fix
> it and give a real timeframe), "deflect" (they acknowledge but stall, shift
> blame, or make it the tenant's problem; vague reassurance with no action is
> deflect), or "unsure" (genuinely ambiguous, or not enough information to tell).
> Output exactly one of: commit, deflect, unsure.

| # | compiler | interpreter | program id | via |
|---|----------|-------------|------------|-----|
| 4 | paw-ft-bs48-20260530 | Qwen3-0.6B | `eb5d6f80a3d715d4a1c2` | direct POST /api/v1/compile (1 retry; first was 504) |

## Notes
- Spec A was byte-identical across compiles #1-#3 (fair model-vs-model test).
- `paw.compile()` has a hard 120s client timeout; the finetuned compiler exceeded
  it, so #3 and #4 use a direct POST with a 300s timeout.
