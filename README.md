# paw-local-eval

An independent, reproducible **local** evaluation of [ProgramAsWeights (PAW)](https://programasweights.com)
(paper: [arXiv 2607.02512](https://arxiv.org/abs/2607.02512), Yuntian Deng).

PAW compiles a plain-English spec into a small LoRA adapter over a frozen
interpreter (GPT-2 124M or Qwen3-0.6B). The result runs locally via llama.cpp and
is called like a normal function, no prompt and no API key at inference time.

This repo tests one question honestly: **how good is it, really?** We compiled the
same classifier three ways, ran it on 100 deliberately adversarial cases on a
laptop, and tried two ways to add an "unsure" bucket.

## The task

Classify a landlord's reply to a repair request as **commit** (agrees to fix, with
a real timeframe) or **deflect** (stalls, shifts blame, or gives vague reassurance
with no action). The hard cases are polite stalls that *sound* cooperative, so
keyword matching fails and it actually tests reasoning.

## Results (100 cases, run locally on an M4 MacBook)

| model | interpreter | accuracy | commit | deflect | median latency |
|-------|-------------|----------|--------|---------|----------------|
| compact | GPT-2 124M | 85% | 36/50 | 49/50 | 13 ms |
| standard | Qwen3-0.6B | 94% | 44/50 | 50/50 | 41 ms |
| finetuned | Qwen3-0.6B | 97% | 50/50 | 47/50 | 38 ms |

## Key findings

- **A 0.6B model, running locally at ~38 ms/call, scores 97%** on an adversarial
  set and is perfect on every non-adversarial case. Genuinely useful.
- **compact (GPT-2 124M) is clearly weaker and biased** toward "deflect" (misses
  even obvious commits). standard vs finetuned (94 vs 97) is **within noise** at
  n=100 (McNemar p=0.51), so we do *not* claim finetuned beats standard. The only
  significant gap is compact < {standard, finetuned}.
- **Sample size was the story.** A 30-case pilot ranked the models in a different
  order, pure noise. Never trust a headline accuracy number; measure on your data.
- **An "unsure" bucket works, but only one way.** Adding a third class to the spec
  (semantic abstention) works: 98.9% on the cases it decides. Thresholding on the
  model's *confidence* fails, it is confidently wrong on its mistakes (errors at
  0.97-1.00 confidence).
- **You own inference, you rent compilation.** Runtime is fully local and keyless;
  compiling a new program always hits PAW's server.

Full write-up with stats and caveats: **[REPORT.md](REPORT.md)**.

## Repo layout

```
data/       test_cases.json (30) and test_cases_v2.json (100): inputs + labels
scripts/    run_eval.py, option_a_3class.py, option_b_confidence.py
results/    per-run detail (every prediction) as markdown
docs/        COMPILE_LOG.md (every compile), TESTLOG.md (working log)
REPORT.md   the full report
```

## Reproduce

Requires Python and the PAW SDK. Inference is local; the first run downloads the
base model (GGUF from Hugging Face) and the adapters once, then caches them.

```bash
pip install -r requirements.txt --extra-index-url https://pypi.programasweights.com/simple/
export PAW_CACHE_DIR=./paw-cache          # where models are cached

python scripts/run_eval.py --program 0c47bf7ce7926eb8e1bf --name compact_gpt2   --cases test_cases_v2.json
python scripts/run_eval.py --program d0d32e56dd072be694bd --name standard_qwen  --cases test_cases_v2.json
python scripts/run_eval.py --program 3b9ea9321333b0351a8a --name finetuned_qwen --cases test_cases_v2.json
python scripts/option_a_3class.py         # the "unsure" bucket via a 3-class spec
python scripts/option_b_confidence.py     # the "unsure" bucket via confidence (fails)
```

Program IDs and the exact specs are in [docs/COMPILE_LOG.md](docs/COMPILE_LOG.md).
Inference is deterministic (temperature 0), so results reproduce exactly.

## Caveats

- Expected labels are the author's judgment; genuinely arguable cases are flagged
  as `debatable` and excluded from the clean score.
- One task, one domain, English only. Rankings may not transfer.
- The set is intentionally hard; a normal real-world stream would score higher.

## Credit

All credit for PAW goes to [Yuntian Deng](https://programasweights.com) and the
paper's authors. This repo is an independent evaluation, not affiliated with them.

## License

MIT, see [LICENSE](LICENSE).
