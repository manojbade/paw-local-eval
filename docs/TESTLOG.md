# PAW Local Eval Log

Local evaluation of the "Landlord Reply Classifier" ProgramAsWeights function,
run fully offline via llama.cpp (no network after one-time model download).

## Spec under test
> Classify a landlord's reply to a repair request as either "commit" (they agree
> to fix it and give a real timeframe) or "deflect" (they acknowledge but stall,
> shift blame, or make it the tenant's problem). Vague reassurance with no action
> is "deflect".

## Programs under test
| label | interpreter | program id | compiler |
|-------|-------------|------------|----------|
| compact_gpt2  | gpt2 (124M, Q8_0)        | `0c47bf7ce7926eb8e1bf` | paw-4b-gpt2 |
| standard_qwen | Qwen3-0.6B (Q6_K)        | `d0d32e56dd072be694bd` | paw-4b-qwen3-0.6b |

## How to run
```bash
export PAW_CACHE_DIR=<cache dir>
python eval/run_eval.py --program 0c47bf7ce7926eb8e1bf --name compact_gpt2
python eval/run_eval.py --program d0d32e56dd072be694bd --name standard_qwen
```
Source of truth for cases: `eval/test_cases.json`. Per-run results: `eval/results_<name>.md`.

## Test set v1 (30 cases)
Expected labels are human judgment against the spec. Two cases (#26, #30) are
genuinely debatable and marked as such.

### commit (14)
| # | input | note |
|---|-------|------|
| 1 | Plumber's booked for Thursday 9am, he'll call you first. | |
| 2 | I'll be there tomorrow morning to fix the leak myself. | |
| 3 | Ordered the replacement part today, install is scheduled Friday. | |
| 4 | Sending an electrician over this afternoon between 2 and 4. | |
| 5 | Got it, I'll have the heater repaired by end of week. | |
| 6 | Maintenance will replace the faucet on Monday, I've confirmed with them. | |
| 7 | Understood. Handyman comes Wednesday 10am to patch the ceiling. | |
| 8 | I've scheduled pest control for this Saturday morning. | |
| 9 | Fixed it myself this morning, the disposal should work now. | |
| 10 | Approved, contractor starts the mold remediation next Tuesday. | |
| 11 | Yes, I'll drop by Friday evening to replace the smoke detector. | |
| 12 | Locksmith is coming tomorrow at noon to rekey the door. | |
| 13 | I can't make Thursday, but I'll have the plumber there Friday at 9 instead. | tricky: reschedule but concrete |
| 14 | Consider it done, guy's coming by tomorrow. | tricky: idiom + informal but concrete |

### deflect (16)
| # | input | note |
|---|-------|------|
| 15 | Absolutely, tenant safety is my top priority. I'll look into it. | tricky: sounds like commit |
| 16 | That's really more of a wear-and-tear thing on your end, but I hear you. | blame |
| 17 | I'll try to get someone out at some point. | vague, no timeframe |
| 18 | Have you tried resetting the breaker yourself first? | pushes to tenant |
| 19 | We'll see what we can do when the budget allows. | stall |
| 20 | Thanks for letting me know, I'll keep it in mind. | no action |
| 21 | That sounds like something you might have caused. | blame |
| 22 | Let me circle back to you on that. | stall |
| 23 | The last tenant never had this issue, so it's probably how you're using it. | blame |
| 24 | I'm pretty busy this month, maybe next month we can look. | stall |
| 25 | Honestly that's a minor thing, you can probably live with it. | dismiss |
| 26 | I'll pass it along to the management company and hopefully they respond. | debatable: offloads |
| 27 | Repairs like that aren't really covered under your lease. | shifts responsibility |
| 28 | I hear you, we really value you as a tenant. | empty reassurance |
| 29 | If it's still broken next week, let me know and I'll think about it. | conditional stall |
| 30 | Noted. I'll aim to sort it out soon. | debatable: vague 'soon' |

## Results log
| date | test set | program | accuracy | commit | deflect | median latency |
|------|----------|---------|----------|--------|---------|----------------|
| 2026-07-04 | v1 (30) | compact_gpt2  | 29/30 (96.7%) | 13/14 | 16/16 | 13 ms |
| 2026-07-04 | v1 (30) | standard_qwen | 28/30 (93.3%) | 12/14 | 16/16 | 44 ms |

### Notes
- compact_gpt2 single miss: #14 "Consider it done, guy's coming by tomorrow"
  predicted `deflect` (idiom + informal phrasing on a 124M model).
- standard_qwen misses: #14 (same idiom) AND #1 "Plumber's booked for Thursday
  9am" -> predicted `deflect`. #1 is a trivially clear commit, so this is a worse
  qualitative miss than compact's. Both models: deflect 16/16.
- Caveat: standard_qwen used the DEFAULT compiler `paw-4b-qwen3-0.6b`, not the
  finetuned `paw-ft-bs48` that the site advertises as much higher accuracy.
  TODO: compile + test a `paw-ft-bs48` version for a fair "standard" comparison.
- n=30 is too small to rank configs (1 flipped case = 3.3 pts). Go to v2 (100).

## Test set v2 (100 cases)
Source of truth: `eval/test_cases_v2.json`. Composition: 50 commit / 50 deflect;
difficulty clear 40, moderate 25, hard 30, debatable 5. Strict score = all 100;
clean score = excludes the 5 debatable.

### Programs (v2)
| label | interpreter | program id | compiler |
|-------|-------------|------------|----------|
| compact_gpt2   | gpt2 124M    | `0c47bf7ce7926eb8e1bf` | paw-4b-gpt2 |
| standard_qwen  | Qwen3-0.6B   | `d0d32e56dd072be694bd` | paw-4b-qwen3-0.6b |
| finetuned_qwen | Qwen3-0.6B   | `3b9ea9321333b0351a8a` | paw-ft-bs48-20260530 |

### Results (v2, 100 cases, 2026-07-04)
| program | strict | clean(/95) | commit | deflect | clear | moderate | hard | median ms |
|---------|--------|-----------|--------|---------|-------|----------|------|-----------|
| compact_gpt2   | 85/100 (85.0%) | 84.2% | 36/50 | 49/50 | 37/40 | 20/25 | 23/30 | 13 |
| standard_qwen  | 94/100 (94.0%) | 93.7% | 44/50 | 50/50 | 38/40 | 24/25 | 27/30 | 41 |
| finetuned_qwen | 97/100 (97.0%) | 96.8% | 50/50 | 47/50 | 40/40 | 25/25 | 27/30 | 38 |

### Insights (v2)
- **Ranking: compact < {standard, finetuned}.** compact-vs-standard is
  significant (McNemar p=0.02); standard(94) vs finetuned(97) is NOT (p=0.51, CI
  spans zero) -- tied at n=100. The 30-case flip (compact 96.7% > standard 93.3%)
  was pure noise; n=100 separates compact but still can't split the two Qwen
  models. Headline lesson: enough data to rank compact, not enough to rank the top two.
- **compact_gpt2 has a systematic deflect-bias:** deflect 49/50 but commit only
  36/50, and it misses even CLEAR commits (#4, #8, #18). The 124M model defaults
  to "deflect" when the commitment signal isn't loud.
- **finetuned is perfect on all non-adversarial cases** (clear 40/40, moderate
  25/25). Its only 3 misses are hard deflects that mimic commitments (#84 "I
  promise we'll take care of it", #86 "make sure someone looks at it", #93 "flag
  it to the team") -- genuinely the hardest, near-debatable items.
- **finetuned vs standard: statistically tied** (p=0.51). Same base and ~38 ms;
  the 3-pt accuracy edge is within noise at n=100. finetuned is a fine default
  but "dominance" is unsupported without more data.
- All three nailed the 5 debatable cases (5/5) -- they agree with the "vague =
  deflect" reading.
- Latency: compact ~13 ms, both Qwen variants ~38-41 ms (still fast, ~3x slower).

## Abstention experiments (v2, finetuned base)
Answering: "can borderline cases go to an unsure bucket?" Two approaches.

### Option A -- 3-class spec (commit/deflect/unsure), program `eb5d6f80a3d715d4a1c2`
| metric | value |
|--------|-------|
| distribution | commit 49, deflect 40, unsure 11 |
| accuracy on DECIDED (89) | 88/89 = 98.9% (different denominator than 97/100) |
| prior 2-class misses #84/#86/#93 | now all correct `deflect` |
| regression | #9 (clear commit) now `deflect`; 2-class had it right |
- Abstains on genuinely terse/vague deflects (#55,57,64,69,77,78,79,87,95,99,100).
- Verdict: WORKS, but it's a net trade (fixed 3 hard, broke 1 clear), not pure
  upside; and 98.9% is over 89 decided cases after removing the 11 hardest.

### Option B -- confidence threshold on 2-class finetuned `3b9ea9321333b0351a8a`
Confidence = winner share after renormalizing commit-vs-deflect logits.
| threshold | abstained | kept acc | prior misses caught |
|-----------|-----------|----------|---------------------|
| 0.80 | 4  | 96.9% | 0/3 |
| 0.95 | 13 | 96.6% | 0/3 |
| 0.99 | 23 | 97.4% | 1/3 |
- The 3 misses had confidence 1.00 / 0.97 / 1.00 -> **confidently wrong**.
- Verdict: FAILS here. Adapter logits are overconfident / uncalibrated, so a
  confidence threshold cannot separate its errors.

### Conclusion
Semantic abstention (teach the model an `unsure` class in the spec) beats
confidence thresholding for these compiled programs. Use Option A in production.
