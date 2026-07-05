# Evaluating ProgramAsWeights (PAW) locally: a hands-on test

**Date:** 2026-07-04
**What this is:** an independent, reproducible local evaluation of
[ProgramAsWeights](https://programasweights.com) (paper: arXiv 2607.02512,
Yuntian Deng, UWaterloo). PAW compiles a natural-language spec into a small LoRA
adapter over a frozen interpreter (GPT-2 124M or Qwen3-0.6B) that runs locally
via llama.cpp. We compiled the same task three ways, evaluated on a 100-case
adversarial set, and tested two "unsure" bucket strategies.

---

## 1. TL;DR findings

1. **The finetuned 0.6B model scores 97/100** on a deliberately adversarial
   set, and **100% on all non-adversarial cases**. Genuinely good for a local,
   ~38 ms/call, keyless classifier.
2. **Compact (85%) is clearly worse than both Qwen variants; standard (94%) and
   finetuned (97%) are statistically tied at n=100.** compact-vs-standard is
   separable (McNemar p=0.02); the 94-vs-97 gap is NOT (McNemar p=0.51, 95% CI on
   the difference = [-2.9, +8.9] pts, spans zero). So the defensible ranking is
   `compact < {standard, finetuned}`. The 30-case pilot flip was pure noise; even
   at n=100 we cannot separate the two Qwen models. **Sample size, and knowing
   when you still don't have enough of it, is the whole game.**
3. **Compact (GPT-2 124M) has a systematic deflect-bias** (commit 36/50 vs
   deflect 49/50), missing even obvious commits. Not just "weaker," biased.
4. **The "unsure" bucket works, but only one way.** Adding a 3rd class to the
   spec (semantic abstention) works: 98.9% on decided cases. Confidence-based
   abstention **fails**, because the adapter is confidently wrong on its errors
   (misclassifications at 0.97-1.00 confidence).
5. **Compile is server-side and unavoidable; runtime is 100% local and keyless.**
   You own inference; you rent compilation.

---

## 2. Setup

- Cloned SDK (MIT), installed in a throwaway venv. Deps: `llama-cpp-python`, `httpx`.
- Runtime: llama.cpp on Apple M4 (Metal). Fully offline after one-time model
  download (base GGUF from Hugging Face, adapter from PAW server).
- Compile: `POST /api/v1/compile`, anonymous (no API key), rate-limited.
- Interpreters: GPT-2 124M (Q8_0, ~134 MB), Qwen3-0.6B (Q6_K, ~594 MB).

## 3. The task (spec under test)

> Classify a landlord's reply to a repair request as either "commit" (they agree
> to fix it and give a real timeframe) or "deflect" (they acknowledge but stall,
> shift blame, or make it the tenant's problem). Vague reassurance with no action
> is "deflect".

Chosen because the hard cases (polite stalls that *sound* cooperative) defeat
keyword matching, so it actually tests reasoning. Full inputs: `test_cases_v2.json`.

## 4. All iterations

### Compiles (see COMPILE_LOG.md)
| # | spec | compiler | interpreter | program id |
|---|------|----------|-------------|------------|
| 1 | 2-class | paw-4b-gpt2          | GPT-2 124M | `0c47bf7ce7926eb8e1bf` |
| 2 | 2-class | paw-4b-qwen3-0.6b    | Qwen3-0.6B | `d0d32e56dd072be694bd` |
| 3 | 2-class | paw-ft-bs48          | Qwen3-0.6B | `3b9ea9321333b0351a8a` |
| 4 | 3-class | paw-ft-bs48          | Qwen3-0.6B | `eb5d6f80a3d715d4a1c2` |

### Eval runs
| run | program | test set | headline |
|-----|---------|----------|----------|
| v1-compact  | #1 | 30 | 29/30 (96.7%) |
| v1-standard | #2 | 30 | 28/30 (93.3%) |
| v2-compact  | #1 | 100 | 85/100 (85.0%) |
| v2-standard | #2 | 100 | 94/100 (94.0%) |
| v2-finetuned| #3 | 100 | 97/100 (97.0%) |
| optA-3class | #4 | 100 | 88/89 decided (98.9%), 11 unsure |
| optB-confidence | #3 | 100 | confidence fails to isolate errors |

## 5. Main result (v2, 100 cases)

| model | accuracy | commit | deflect | clear | moderate | hard | median ms |
|-------|----------|--------|---------|-------|----------|------|-----------|
| compact (GPT-2 124M) | 85% | 36/50 | 49/50 | 37/40 | 20/25 | 23/30 | 13 |
| standard (Qwen3-0.6B) | 94% | 44/50 | 50/50 | 38/40 | 24/25 | 27/30 | 41 |
| **finetuned (Qwen3-0.6B)** | **97%** | 50/50 | 47/50 | 40/40 | 25/25 | 27/30 | 38 |

Test set: 50 commit / 50 deflect; difficulty clear 40 / moderate 25 / hard 30 /
debatable 5. finetuned's only 3 misses are hard deflects that mimic commitments.

## 6. The "unsure" bucket experiment

**Option A -- 3rd class in the spec (`eb5d6f80a3d715d4a1c2`)**
- commit 49 / deflect 40 / unsure 11; **decided accuracy 88/89 = 98.9%**
  (over the 89 decided cases only -- NOT head-to-head with the 97/100 above,
  which is over all 100).
- Fixed the 2-class model's 3 hard misses, BUT regressed one clear commit: #9
  "Fixed the disposal myself this morning, should work now" -> deflect (the
  2-class model got #9 right). So it's a net trade, not pure upside.
- Abstains on genuinely vague/terse deflects.

**Option B -- confidence threshold on the 2-class finetuned model**
| threshold | abstained | kept accuracy | prior misses caught |
|-----------|-----------|---------------|---------------------|
| 0.80 | 4  | 96.9% | 0/3 |
| 0.95 | 13 | 96.6% | 0/3 |
| 0.99 | 23 | 97.4% | 1/3 |
- The 3 errors scored 1.00 / 0.97 / 1.00 confidence. Uncalibrated adapter.
- Method caveat: confidence = renormalized first-token logits of `commit`(17413)
  vs `deflect` (first token `def`=750; the model emits `def`+`lect`). `def` is not
  unique to "deflect", so this is a coarse 2-token proxy. It is consistent with
  greedy output (0/100 argmax-vs-greedy disagreements), so the conclusion is
  robust, but the confidence value itself is approximate.

**Conclusion:** teach abstention semantically (Option A); don't rely on logit
confidence (Option B).

## 7. Deployment recommendation

- Prefer a **Qwen variant** over compact (12-pt gap, statistically real). Between
  standard and finetuned the difference is within noise at n=100; finetuned is a
  reasonable default (same ~38 ms, perfect on non-adversarial cases here), but
  don't claim it beats standard without a larger eval.
- For tenant-facing or higher-stakes routing, use the **3-class variant** and send
  `unsure` to human review.
- Self-host: mirror the base GGUF (Hugging Face) + the `.paw` adapter in your own
  artifact store, set `PAW_OFFLINE=1`, scale stateless on EC2. Only compilation
  needs their service.

## 8. Honest caveats

- **standard vs finetuned is within noise** at n=100 (McNemar p=0.51). Only
  compact-vs-Qwen is significant (p=0.02). Do not rank the two Qwen models.
- Expected labels are **our judgment**; 5 cases flagged debatable and excluded
  from the clean score. #82 and #88 (firm-sounding assurances labeled deflect) are
  also arguable. Others are arguable.
- One task, one domain, English only. Rankings may not transfer.
- The adversarial set is intentionally hard; real-world streams would score higher.
- n was the story: never trust a marketing accuracy number; eval on your own data.

## 8a. Independent audit

An independent adversarial review re-ran everything (deterministic, all numbers
reproduced) and corrected three things now folded into this report: (1) the
standard-vs-finetuned "dominance" overclaim -> tied; (2) an undisclosed Option A
regression on #9; (3) an Option B confidence-proxy caveat. Verified clean: no
cross-case contamination (identical under shuffled/reversed order), safe output
parsing, no transcription errors, Option B argmax consistent with greedy output.

## 9. Reproduce

```bash
pip install -r requirements.txt --extra-index-url https://pypi.programasweights.com/simple/
export PAW_CACHE_DIR=./paw-cache
python scripts/run_eval.py --program 3b9ea9321333b0351a8a --name finetuned_qwen --cases test_cases_v2.json
python scripts/option_a_3class.py
python scripts/option_b_confidence.py
```

### Files
- `data/test_cases.json` (v1, 30) / `data/test_cases_v2.json` (v2, 100) -- inputs + labels
- `docs/COMPILE_LOG.md` -- every compile (spec + compiler + program id)
- `docs/TESTLOG.md` -- working log with all runs and insights
- `scripts/*.py` -- runners
- `results/results_*.md` -- per-run detail (every prediction)
