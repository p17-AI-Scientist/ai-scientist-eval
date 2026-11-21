"""Generate grading guides (point rubrics) for LLM-judged questions with a stronger model.

    set -a; . ./.env; set +a
    python baselines/generate_rubrics.py configs/exams/core_dev_hard.yaml            # GLM-5.3
    python baselines/generate_rubrics.py configs/exams/core_dev_hard.yaml --force    # regenerate

For each open-ended task in the exam config, the model gets what the judge gets today (the
criterion text from tests/judge.toml: question, context, current rubric) plus the reference
solution, and writes a guide a weaker judge can follow: key points with points that add up to the
maximum, correct variants that must get full credit (other conventions, tighter or equivalent
results, other valid reasons), things not to deduct for, and typical errors with their cost. The
reference stays the authority; the guide only spells it out. Model answers are NOT shown, so the
guide does not adapt to the models being graded.

Output: rubrics/<model-short>/<task>.json (gitignored: it restates exam content). The script
prints only ids, counts and checks, never the text.
"""

import argparse
import concurrent.futures as cf
import json
import os
import re
import sys
import threading
import time
import tomllib
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
URL = "https://api.swissai.svc.cscs.ch/v1/chat/completions"

SYSTEM = """You write grading guides for university exam questions. A weaker LLM judge will grade \
student answers with your guide, next to the official reference solution. That judge tends to \
anchor on the exact form of the reference: it deducts points when a correct answer uses another \
convention, states a tighter or equivalent result, or gives a different valid reason than the \
reference does. Your guide must prevent that while keeping the grading strict on real errors.

Rules:
- The official reference solution is the authority on what is correct. Do not change the expected \
results. If the reference states something that depends on a convention or definition (for \
example a constant factor in a bound that depends on how an advantage is defined), say so and \
list the other correct forms.
- Points must add up exactly to the question's maximum. Split them over the parts or steps the \
question asks for, in the order of the question.
- Accepted variants: list concretely the other answers that are fully correct (equivalent \
formulas, other notation, tighter valid bounds, other valid methods or reasons, answers in German \
or English). The judge must give them full credit.
- Do not deduct for: list the things a strict judge might wrongly penalise (style, length, \
missing derivations the question does not ask for, extra correct material, a different but valid \
order or structure).
- Deductions: list the typical real errors and how many points each costs.
- Be concise and concrete. Write for a judge that has the reference solution in front of it; do \
not restate the full solution.
- If the question or reference seems wrong, ambiguous, or depends on a figure you cannot see, say \
so in "concerns" rather than guessing.

Return only JSON with this shape:
{"max_points": <number>,
 "key_points": [{"part": "<part or step label>", "points": <number>, "award_if": "<what earns these points>"}],
 "accepted_variants": ["..."],
 "do_not_deduct": ["..."],
 "deductions": [{"error": "...", "points": <number>}],
 "concerns": "<empty string if none>"}"""


def task_dirs(exam_config: Path) -> list[Path]:
    text = exam_config.read_text()
    base = (ROOT / re.search(r"path:\s*(\S+)", text).group(1)).resolve()
    names = re.findall(r"^\s+- ([\w.-]+)\s*(?:#.*)?$", text, re.MULTILINE)
    return [base / n for n in names if (base / n).is_dir()]


def judge_inputs(task: Path) -> dict | None:
    """The LLM criterion text and reference of an LLM-judged task; None for code-checked tasks."""
    jt = task / "tests" / "judge.toml"
    if not jt.exists():
        return None
    j = tomllib.loads(jt.read_text())
    crit = [c for c in j.get("criterion", []) if c.get("description")]
    if not crit:
        return None
    meta = tomllib.loads((task / "task.toml").read_text()).get("metadata", {})
    return {"criterion": crit[0]["description"], "reference": (task / "tests" / "reference.md").read_text(),
            "max_points": meta.get("max_points"), "type": meta.get("question_type")}


def call(model: str, inputs: dict, max_tokens: int) -> tuple[dict, dict]:
    user = (f"Maximum points: {inputs['max_points']}\n\n"
            f"=== What the judge receives today (question, context, current rubric) ===\n{inputs['criterion']}\n\n"
            f"=== Official reference solution ===\n{inputs['reference']}\n\n"
            "Write the grading guide as JSON.")
    body = json.dumps({"model": model, "temperature": 0.2, "max_tokens": max_tokens,
                       "messages": [{"role": "system", "content": SYSTEM}, {"role": "user", "content": user}]}).encode()
    req = urllib.request.Request(URL, body, {"Authorization": "Bearer " + os.environ["KEY"],
                                             "Content-Type": "application/json"})
    last, attempt, waited = None, 0, 0.0
    while attempt < 4:
        try:
            r = json.load(urllib.request.urlopen(req, timeout=900))
            c = r["choices"][0]
            text = (c["message"].get("content") or "").strip()
            m = re.search(r"\{.*\}", text, re.DOTALL)
            guide = json.loads(m.group(0)) if m else None
            if isinstance(guide, dict):
                return guide, {"finish_reason": c.get("finish_reason"), "usage": r.get("usage"),
                               "attempts": attempt + 1, "rate_limited_s": round(waited)}
            last = f"no JSON (finish {c.get('finish_reason')})"
        except urllib.error.HTTPError as e:
            body = e.read()[:300].decode(errors="replace")
            if e.code == 429 and waited < 3 * 3600:  # shared rate limit: wait as told, don't count it
                hint = re.search(r"after (\d+) seconds", body)
                pause = int(hint.group(1)) + 5 if hint else 60
                waited += pause
                time.sleep(pause)
                continue
            last = f"HTTP {e.code}: {body[:200]}"
        except (OSError, ValueError, KeyError) as e:  # network, bad JSON
            last = type(e).__name__
        attempt += 1
        time.sleep(60 * attempt)
    raise RuntimeError(last)


def check(guide: dict, max_points) -> list[str]:
    problems = []
    try:
        total = sum(float(k["points"]) for k in guide.get("key_points", []))
    except (TypeError, ValueError, KeyError):
        return ["key_points malformed"]
    if max_points is not None and abs(total - float(max_points)) > 1e-6:
        problems.append(f"points sum {total:g} != max {max_points:g}")
    for f in ("key_points", "accepted_variants", "do_not_deduct", "deductions"):
        if not isinstance(guide.get(f), list):
            problems.append(f"{f} missing")
    return problems


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("exam_config", type=Path)
    p.add_argument("--model", default="CSCS-Inference/zai-org/GLM-5.3")
    p.add_argument("--max-tokens", type=int, default=16000)
    p.add_argument("--workers", type=int, default=1)
    p.add_argument("--interval", type=float, default=60.0,
                   help="seconds between requests (the API key allows 15 requests/min, shared with runs)")
    p.add_argument("--force", action="store_true")
    args = p.parse_args(argv)
    out_dir = ROOT / "rubrics" / args.model.split("/")[-1].lower()
    out_dir.mkdir(parents=True, exist_ok=True)

    todo, skipped = [], {"code-checked": 0, "exists": 0}
    for task in task_dirs(args.exam_config):
        inputs = judge_inputs(task)
        if inputs is None:
            skipped["code-checked"] += 1
        elif (out_dir / f"{task.name}.json").exists() and not args.force:
            skipped["exists"] += 1
        else:
            todo.append((task, inputs))
    print(f"{len(todo)} to generate with {args.model}; skipped {skipped}", flush=True)

    gate, next_at = threading.Lock(), [0.0]

    def one(item):
        task, inputs = item
        with gate:  # space requests out: the rate limit is per API key, shared with running jobs
            time.sleep(max(0.0, next_at[0] - time.time()))
            next_at[0] = time.time() + args.interval
        guide, info = call(args.model, inputs, args.max_tokens)
        problems = check(guide, inputs["max_points"])
        rec = {"task": task.name, "model": args.model, "generated_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
               "max_points": inputs["max_points"], "checks": problems, "guide": guide} | info
        (out_dir / f"{task.name}.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1) + "\n")
        return task.name, problems, info

    failed = 0
    with cf.ThreadPoolExecutor(args.workers) as ex:
        for fut in cf.as_completed([ex.submit(one, it) for it in todo]):
            try:
                name, problems, info = fut.result()
                u = info["usage"] or {}
                print(f"  ok   {name}  {u.get('completion_tokens')} tokens  {'; '.join(problems) or 'checks pass'}", flush=True)
            except RuntimeError as e:
                failed += 1
                print(f"  FAIL {type(e).__name__}: {str(e)[:80]}", flush=True)
    print(f"done: {len(todo) - failed} written to {out_dir.relative_to(ROOT)}, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
