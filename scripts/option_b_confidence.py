"""
Option B: confidence-based abstention on the 2-class finetuned program.

We read the model's next-token logits after the prompt, renormalize over the two
label tokens (commit vs deflect), and treat the winner's share as a 2-class
confidence. Cases below a threshold are routed to 'unsure'.

Finding: the finetuned model is *confidently wrong* on its errors, so a
confidence threshold cannot isolate them. Semantic abstention (Option A) works;
this does not.
"""
import json, math
from pathlib import Path
import llama_cpp
import programasweights as paw

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
RESULTS = ROOT / "results"
PROGRAM = "3b9ea9321333b0351a8a"   # finetuned 2-class
PRIOR_MISSES = {84, 86, 93}

data = json.loads((DATA / "test_cases_v2.json").read_text())
cases = data["cases"]
fn = paw.function(PROGRAM)

llm = fn._llm

def first_token_ids(words):
    ids = set()
    for w in words:
        toks = llm.tokenize(w.encode("utf-8"), add_bos=False, special=True)
        if toks:
            ids.add(toks[0])
    return ids

# NOTE: for this Qwen tokenizer the model's actual first token for a "deflect"
# decision is `def`(750) (it emits def+lect), and `commit`(17413) for commit.
# `def`(750) is included via tokenize("deflect")[0]. Caveat: `def` is not unique
# to "deflect", so this 2-token renormalization is a coarse confidence proxy. It
# is consistent with greedy output (0/100 argmax-vs-greedy mismatch), so the
# abstention conclusion holds, but the confidence value itself is approximate.
commit_ids = first_token_ids(["commit", " commit"])
deflect_ids = first_token_ids(["deflect", " deflect"])

def label_probs(text):
    llm.n_tokens = fn._n_prefix
    toks = llm.tokenize((text + fn._suffix_text).encode("utf-8"), add_bos=False, special=True)
    llm.eval(toks)
    logits_ptr = llama_cpp.llama_get_logits(llm.ctx)
    lc = max(logits_ptr[i] for i in commit_ids)
    ld = max(logits_ptr[i] for i in deflect_ids)
    m = max(lc, ld)
    ec, ed = math.exp(lc - m), math.exp(ld - m)
    return ec / (ec + ed), ed / (ec + ed)

rows = []
for c in cases:
    pc, pd = label_probs(c["input"])
    pred = "commit" if pc >= pd else "deflect"
    rows.append({**c, "pred": pred, "conf": max(pc, pd)})

base_correct = sum(r["pred"] == r["expected"] for r in rows)
print(f"[confB] base (no abstention): {base_correct}/100 = {base_correct}%")
print(f"[confB] confidence of prior misses: "
      + ", ".join(f"#{r['id']}={r['conf']:.2f}({r['pred']})" for r in rows if r['id'] in PRIOR_MISSES))
print(f"[confB] threshold sweep:")
print(f"   thr  abstain  kept_acc  misses_caught")
sweep = []
for thr in [0.60, 0.70, 0.80, 0.90, 0.95, 0.99]:
    kept = [r for r in rows if r["conf"] >= thr]
    abst = [r for r in rows if r["conf"] < thr]
    kept_correct = sum(r["pred"] == r["expected"] for r in kept)
    kept_acc = kept_correct / len(kept) * 100 if kept else 0.0
    caught = sum(1 for r in abst if r["id"] in PRIOR_MISSES)
    sweep.append((thr, len(abst), kept_acc, caught, len(kept)))
    print(f"   {thr:.2f}  {len(abst):>7}  {kept_acc:7.1f}%  {caught}/3")

RESULTS.mkdir(exist_ok=True)
out = RESULTS / "results_finetuned_confidence.md"
L = [f"# Option B results: confidence abstention, finetuned 2-class (`{PROGRAM}`)", "",
     f"- Base accuracy (no abstention): {base_correct}/100",
     "- Confidence = winner's share after renormalizing commit-vs-deflect logits.",
     "- The 3 known misses score 0.97-1.00 confidence: the adapter is confidently wrong.", "",
     "## Threshold sweep", "", "| threshold | abstained | kept | accuracy on kept | prior misses caught |",
     "|---|---|---|---|---|"]
for thr, nab, acc, caught, nkept in sweep:
    L.append(f"| {thr:.2f} | {nab} | {nkept} | {acc:.1f}% | {caught}/3 |")
L += ["", "## Per-case confidence (sorted low to high)", "",
      "| # | difficulty | expected | pred | conf | input |", "|---|---|---|---|---|---|"]
for r in sorted(rows, key=lambda r: r["conf"]):
    safe = r["input"].replace("|", "\\|")
    mark = "" if r["pred"] == r["expected"] else " **WRONG**"
    L.append(f"| {r['id']} | {r['difficulty']} | {r['expected']} | {r['pred']}{mark} | {r['conf']:.2f} | {safe} |")
out.write_text("\n".join(L) + "\n")
print(f"[confB] results -> {out}")
