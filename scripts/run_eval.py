"""
PAW local evaluation runner.

Runs every case in a cases JSON through a compiled program (locally via
llama.cpp), scores against expected labels, and writes a results markdown file.

Usage:
    PAW_CACHE_DIR=... python scripts/run_eval.py --program <id> --name <label> [--cases <file>]

Examples:
    python scripts/run_eval.py --program 3b9ea9321333b0351a8a --name finetuned_qwen --cases test_cases_v2.json
"""
import argparse, json, time
from pathlib import Path
import programasweights as paw

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
RESULTS = ROOT / "results"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--program", required=True)
    ap.add_argument("--name", required=True)
    ap.add_argument("--cases", default="test_cases.json", help="file name under data/ or an absolute path")
    args = ap.parse_args()

    cases_path = Path(args.cases)
    if not cases_path.is_absolute():
        cases_path = DATA / cases_path.name
    data = json.loads(cases_path.read_text())
    cases = data["cases"]

    print(f"[{args.name}] loading program {args.program} ...")
    t0 = time.time()
    fn = paw.function(args.program)
    load_s = time.time() - t0
    print(f"[{args.name}] loaded in {load_s:.1f}s, running {len(cases)} cases\n")

    rows = []
    lat = []
    for c in cases:
        t = time.time()
        raw = fn(c["input"])
        ms = (time.time() - t) * 1000
        lat.append(ms)
        pred = raw.strip().lower().split()[0] if raw.strip() else "(empty)"
        ok = pred == c["expected"]
        rows.append({**c, "pred": pred, "ok": ok, "ms": ms, "difficulty": c.get("difficulty", "clear")})

    n = len(rows)
    correct = sum(r["ok"] for r in rows)
    non_deb = [r for r in rows if r["difficulty"] != "debatable"]
    clean_correct = sum(r["ok"] for r in non_deb)

    cls = {}
    for r in rows:
        cls.setdefault(r["expected"], [0, 0])
        cls[r["expected"]][1] += 1
        cls[r["expected"]][0] += r["ok"]
    diff = {}
    for r in rows:
        diff.setdefault(r["difficulty"], [0, 0])
        diff[r["difficulty"]][1] += 1
        diff[r["difficulty"]][0] += r["ok"]

    med = sorted(lat)[len(lat) // 2]

    print(f"[{args.name}] Accuracy (all {n}):        {correct}/{n} = {correct/n*100:.1f}%")
    print(f"[{args.name}] Accuracy (excl debatable): {clean_correct}/{len(non_deb)} = {clean_correct/len(non_deb)*100:.1f}%")
    print("  by class:      " + ", ".join(f"{k} {v[0]}/{v[1]}" for k, v in sorted(cls.items())))
    order = ["clear", "moderate", "hard", "debatable"]
    print("  by difficulty: " + ", ".join(f"{k} {diff[k][0]}/{diff[k][1]}" for k in order if k in diff))
    print(f"  latency: median {med:.0f} ms (min {min(lat):.0f} / max {max(lat):.0f}), load {load_s:.1f}s")

    misses = [r for r in rows if not r["ok"]]
    if misses:
        print(f"\n  MISSES ({len(misses)}):")
        for r in misses:
            print(f"    #{r['id']:>3} [{r['difficulty']:9}] exp {r['expected']:7} got {r['pred']:9} | {r['input']}")

    RESULTS.mkdir(exist_ok=True)
    out = RESULTS / f"results_{args.name}.md"
    L = [f"# Eval results: {args.name}", ""]
    L += [f"- Program: `{args.program}`   Cases: `{cases_path.name}`   n={n}"]
    L += [f"- **Accuracy (all): {correct}/{n} = {correct/n*100:.1f}%**"]
    L += [f"- Accuracy (excl debatable): {clean_correct}/{len(non_deb)} = {clean_correct/len(non_deb)*100:.1f}%"]
    L += ["- By class: " + ", ".join(f"{k} {v[0]}/{v[1]}" for k, v in sorted(cls.items()))]
    L += ["- By difficulty: " + ", ".join(f"{k} {diff[k][0]}/{diff[k][1]}" for k in order if k in diff)]
    L += [f"- Latency: median {med:.0f} ms (min {min(lat):.0f} / max {max(lat):.0f}); load {load_s:.1f}s", ""]
    if misses:
        L += ["## Misses", "", "| # | difficulty | expected | predicted | input |", "|---|---|---|---|---|"]
        for r in misses:
            safe = r["input"].replace("|", "\\|")
            L.append(f"| {r['id']} | {r['difficulty']} | {r['expected']} | {r['pred']} | {safe} |")
        L += [""]
    L += ["## All cases", "", "| # | result | difficulty | expected | predicted | ms | input |",
          "|---|---|---|---|---|---|---|"]
    for r in rows:
        res = "PASS" if r["ok"] else "**FAIL**"
        safe = r["input"].replace("|", "\\|")
        L.append(f"| {r['id']} | {res} | {r['difficulty']} | {r['expected']} | {r['pred']} | {r['ms']:.0f} | {safe} |")
    out.write_text("\n".join(L) + "\n")
    print(f"\n[{args.name}] results -> {out}")


if __name__ == "__main__":
    main()
