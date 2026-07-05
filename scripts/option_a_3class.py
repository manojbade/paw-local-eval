"""
Option A: 3-class program (commit / deflect / unsure) run on the v2 set.

The v2 labels are 2-class, so we measure:
  - label distribution (how many unsure)
  - accuracy on the DECIDED cases (pred != unsure) vs expected
  - abstention by difficulty
  - whether the finetuned 2-class misses (#84,#86,#93) got routed to unsure
  - any regressions (clear/moderate cases the 2-class model got right)
"""
import json
from pathlib import Path
from collections import Counter
import programasweights as paw

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
RESULTS = ROOT / "results"
PROGRAM = "eb5d6f80a3d715d4a1c2"  # 3-class finetuned
PRIOR_MISSES = {84, 86, 93}       # finetuned 2-class hard-deflect misses

data = json.loads((DATA / "test_cases_v2.json").read_text())
cases = data["cases"]
fn = paw.function(PROGRAM)

rows = []
for c in cases:
    out_str = fn(c["input"]).strip().lower()
    pred = out_str.split()[0] if out_str else "(empty)"
    rows.append({**c, "pred": pred})

dist = Counter(r["pred"] for r in rows)
decided = [r for r in rows if r["pred"] in ("commit", "deflect")]
dec_correct = sum(r["pred"] == r["expected"] for r in decided)
unsure = [r for r in rows if r["pred"] == "unsure"]
regressions = [r for r in decided if r["pred"] != r["expected"]]

print(f"[3class] label distribution: {dict(dist)}")
print(f"[3class] decided {len(decided)}/100, accuracy on decided: {dec_correct}/{len(decided)} = {dec_correct/len(decided)*100:.1f}%")
print(f"[3class] routed to unsure: {len(unsure)} (ids {sorted(r['id'] for r in unsure)})")
by = {}
for r in rows:
    by.setdefault(r["difficulty"], Counter())[r["pred"]] += 1
for d in ["clear", "moderate", "hard", "debatable"]:
    if d in by:
        print(f"   {d:9}: {dict(by[d])}")
print(f"[3class] prior 2-class misses {sorted(PRIOR_MISSES)} -> "
      + ", ".join(f"#{r['id']}={r['pred']}" for r in rows if r['id'] in PRIOR_MISSES))
print(f"[3class] decided-but-wrong (regressions): "
      + (", ".join(f"#{r['id']}({r['difficulty']}) exp {r['expected']} got {r['pred']}" for r in regressions) or "none"))

RESULTS.mkdir(exist_ok=True)
out = RESULTS / "results_finetuned_3class.md"
L = [f"# Option A results: 3-class finetuned (`{PROGRAM}`)", "",
     f"- Label distribution: {dict(dist)}",
     f"- Decided (not unsure): {len(decided)}/100; accuracy on decided {dec_correct}/{len(decided)} = {dec_correct/len(decided)*100:.1f}%",
     f"- Routed to unsure: {len(unsure)} (ids {sorted(r['id'] for r in unsure)})",
     f"- Regressions vs 2-class: {', '.join('#'+str(r['id']) for r in regressions) or 'none'}", "",
     "| # | difficulty | expected | predicted | input |", "|---|---|---|---|---|"]
for r in rows:
    safe = r["input"].replace("|", "\\|")
    mark = "" if r["pred"] == r["expected"] else (" (unsure)" if r["pred"] == "unsure" else " **WRONG**")
    L.append(f"| {r['id']} | {r['difficulty']} | {r['expected']} | {r['pred']}{mark} | {safe} |")
out.write_text("\n".join(L) + "\n")
print(f"[3class] results -> {out}")
