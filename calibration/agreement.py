#!/usr/bin/env python3
"""Compare every judge with the reference grades on the calibration items.

    python calibration/agreement.py                      # reference: "me" where graded, else "claude"
    python calibration/agreement.py --ref claude         # or: me, consensus (mean of both)
    python calibration/agreement.py --only calibration/samples/review_me.txt --format csv

Reads items.jsonl, human_grades.jsonl and results/<judge>.jsonl (only rows graded with the judge's
current settings in judges.toml). Per judge, over the questions that have a reference grade:
  answer MAE  mean |judge - reference| summed over one solver answer's questions, in % of their max
              points: each answer counts once, so a problem with many small questions does not dominate
  q MAE       the same per question, in % of the question's max points
  bias        mean (judge - reference) per question, in % of max: > 0 means the judge is more lenient
  exact       share of questions where the judge gave exactly the reference points
  >=25%       questions where the judge is off by at least 25% of max points
  proofs / other   answer MAE on Advanced Algorithms (proofs) and on Compiler Design
  spread      mean (max - min) over the judge's samples, in % of max: how much a single sample varies
  failed      questions whose grading failed (no score), e.g. a timeout; Harbor would record a trial error
  median s    median wall time per question (all samples)
The two manual graders are compared with each other in the same way (first row), as a noise floor.
"""
import argparse
import json
import statistics
from collections import defaultdict
from pathlib import Path

from run_judges import HERE, RESULTS, load_jsonl, load_judges, settings_sha


def load_refs() -> dict[str, dict[str, dict]]:
    """item id -> grader -> latest grade."""
    out: dict[str, dict[str, dict]] = defaultdict(dict)
    for d in load_jsonl(HERE / "human_grades.jsonl"):
        if d.get("clear"):
            out[d["item_id"]].pop(d["grader"], None)
        else:
            out[d["item_id"]][d["grader"]] = d
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--ref", default="auto", help='"me", "claude", "consensus", or "auto" (me where graded, else claude)')
    ap.add_argument("--only", type=Path, help="file of item ids")
    ap.add_argument("--format", choices=["markdown", "csv"], default="markdown")
    args = ap.parse_args(argv)

    items = {it["item_id"]: it for it in load_jsonl(HERE / "items.jsonl")}
    if args.only:
        ids = {l.split("#")[0].strip() for l in args.only.read_text().splitlines()} - {""}
        items = {k: v for k, v in items.items() if k in ids}
    refs = load_refs()

    def ref(k):
        h = refs.get(k, {})
        if args.ref == "consensus" and "me" in h and "claude" in h:
            return (h["me"]["points"] + h["claude"]["points"]) / 2
        if args.ref in ("auto", "consensus"):
            g = h.get("me") or h.get("claude")
        else:
            g = h.get(args.ref)
        return None if g is None else g["points"]

    def stats(score_of, keys, extra=None):
        rows = []
        for k in keys:
            r, s = ref(k), score_of(k)
            if r is None or s is None:
                continue
            it = items[k]
            rows.append({"k": k, "answer": it["source"]["key"], "max": it["question"]["max_points"],
                         "d": s - r, "proof": it["question"]["subject"] == "advanced_algorithms"})
        if not rows:
            return None
        by_answer = defaultdict(list)
        for x in rows:
            by_answer[x["answer"]].append(x)
        ans = [{"err": abs(sum(x["d"] for x in xs)) / sum(x["max"] for x in xs) * 100, "proof": xs[0]["proof"]}
               for xs in by_answer.values()]
        mean = lambda v: sum(v) / len(v) if v else None
        return {"n": len(rows), "answers": len(ans), "amae": mean([a["err"] for a in ans]),
                "qmae": mean([abs(x["d"]) / x["max"] * 100 for x in rows]),
                "bias": mean([x["d"] / x["max"] * 100 for x in rows]),
                "exact": mean([abs(x["d"]) < 1e-9 for x in rows]),
                "big": sum(abs(x["d"]) / x["max"] >= 0.25 for x in rows),
                "proofs": mean([a["err"] for a in ans if a["proof"]]),
                "other": mean([a["err"] for a in ans if not a["proof"]])} | (extra or {})

    # Noise floor: the other manual grader, on the questions both graded.
    table = []
    other = {"me": "claude", "auto": "claude", "claude": "me"}.get(args.ref)
    if other:
        both = [k for k in items if {"me", "claude"} <= set(refs.get(k, {}))]
        s = stats(lambda k: refs[k][other]["points"], both)
        if s:
            table.append((f"({other}, manual)", s))

    judges = load_judges()
    for name, judge in judges.items():
        sha = settings_sha(judge)
        latest = {}
        for r in load_jsonl(RESULTS / f"{name}.jsonl"):
            if r.get("settings_sha") == sha and r["item_id"] in items:
                if "score" in r or r["item_id"] not in latest or "score" not in latest[r["item_id"]]:
                    latest[r["item_id"]] = r  # a later success replaces a failure, never the other way
        if not latest:
            continue
        ok = {k: r for k, r in latest.items() if "score" in r}
        spreads = [(max(p["points"] for p in r["samples"]) - min(p["points"] for p in r["samples"]))
                   / items[k]["question"]["max_points"] * 100 for k, r in ok.items()]
        lat = [r["latency_seconds"] for r in latest.values()]
        extra = {"spread": statistics.mean(spreads) if spreads else None, "failed": len(latest) - len(ok),
                 "lat": statistics.median(lat) if lat else None}
        s = stats(lambda k: ok[k]["score"] if k in ok else None, list(items), extra)
        if s:
            table.append((name, s))
        elif extra["failed"]:
            table.append((name, {"n": 0, "answers": 0, "amae": None, "qmae": None, "bias": None, "exact": None,
                                 "big": 0, "proofs": None, "other": None} | extra))

    table.sort(key=lambda x: (not x[0].startswith("("), x[1]["amae"] if x[1]["amae"] is not None else 1e9))
    n_ref = sum(ref(k) is not None for k in items)
    fmt = lambda x, d=1: "–" if x is None else f"{x:.{d}f}"
    head = ["judge", "questions", "answer MAE %", "q MAE %", "bias %", "exact", ">=25%", "proofs", "other",
            "spread %", "failed", "median s"]
    lines = [[name, f"{s['n']}/{n_ref}", fmt(s["amae"]), fmt(s["qmae"]),
              "–" if s["bias"] is None else f"{s['bias']:+.1f}",
              "–" if s["exact"] is None else f"{100 * s['exact']:.0f}%", str(s["big"]), fmt(s["proofs"]),
              fmt(s["other"]), fmt(s.get("spread")), str(s.get("failed", "–")), fmt(s.get("lat"), 0)]
             for name, s in table]
    if args.format == "csv":
        print(",".join(head))
        for l in lines:
            print(",".join(l))
    else:
        print(f"Reference: {args.ref} · {n_ref}/{len(items)} questions have a reference grade\n")
        print("| " + " | ".join(head) + " |\n|" + "---|" * len(head))
        for l in lines:
            print("| " + " | ".join(l) + " |")
        if len(table) == (1 if table and table[0][0].startswith("(") else 0):
            print("\nNo judge results yet: run calibration/run_judges.py first.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
