"""Have a second model audit the generated grading guides against the reference, and fix them.

    set -a; . ./.env; set +a
    python baselines/review_rubrics.py configs/exams/core_dev.yaml --rubrics rubrics/glm-5.3
    python baselines/review_rubrics.py ... --model RCP-AIaaS/Qwen/Qwen3.5-397B-A17B --tasks <task> ...

The reviewer sees what the guide writer saw (criterion text and reference) plus the guide, and
looks for the failure modes found by hand: narrowing the reference to its one approach, invented
requirements or deductions, wrong or over-lenient accepted variants, contradictions, points for
exam logistics. It returns a verdict, the issues, and (for "revise") a corrected guide in the same
shape. Output: rubrics/<rubrics-name>+<reviewer-short>/<task>.json with the corrected guide (or the
original one, if the verdict is "ok") under "guide", so regrade.py can use the folder directly; the
review itself is kept under "review". Prints only ids, verdicts, counts and checks.
"""

import argparse
import concurrent.futures as cf
import json
import sys
import threading
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from generate_rubrics import ROOT, call, check, judge_inputs, task_context, task_dirs

SYSTEM = """You audit grading guides for university exam questions. Another model wrote the guide \
for a weaker LLM judge, which grades student answers with the guide next to the official \
reference solution. Students write the whole answer in one Markdown file; they cannot save files, \
run software or attach figures. Check the guide against the question and the reference, and look \
for these problems:
1. Narrowing: the guide treats the one approach, construction, counterexample, method or helper \
the reference happens to use as the only acceptable one, so other valid answers would lose points.
2. Invented requirements or deductions that the question and reference do not imply.
3. Accepted variants or "do not deduct" items that are actually wrong or too lenient, or that \
change the expected results of the reference.
4. Contradictions between key points, accepted variants and deductions, or overlapping \
deductions that would double-penalise one error.
5. Points awarded or deducted for exam logistics: file names or locations, saving, exporting or \
printing commands, file formats, readability, page rules.
6. Wrong subject matter in the guide itself (a false statement about the topic).
Do not flag matters of taste. Keep the point split unless it is clearly wrong.
When you widen what earns credit, keep the guide strict on real gaps: a valid alternative must \
still meet the same bar as the reference (e.g. it must actually achieve what the reference's \
mechanism achieves, a counterexample must actually be valid), and partial or weaker answers keep \
partial credit. Your revision must not make the guide more lenient on errors.

Return only JSON:
{"verdict": "ok" | "revise",
 "issues": [{"problem": 1-6, "field": "<key_points|accepted_variants|do_not_deduct|deductions>", \
"severity": "major" | "minor", "what": "<one sentence>"}],
 "revised_guide": <null if verdict is ok; otherwise the full corrected guide with exactly the \
same keys as the input guide, points still adding up to the maximum>}
Use "revise" only for at least one major issue: one that would change a correct answer's score \
by a noticeable amount, or give credit for a wrong answer. Write math in plain text or Unicode, \
never LaTeX with backslashes."""


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("exam_config", type=Path)
    p.add_argument("--rubrics", type=Path, required=True, help="folder of guides to review")
    p.add_argument("--model", default="RCP-AIaaS/moonshotai/Kimi-K3.1-Pro")
    p.add_argument("--out", type=Path, help="default: rubrics/<rubrics-name>+<model-short>")
    p.add_argument("--tasks", nargs="+", help="only these tasks")
    p.add_argument("--max-tokens", type=int, default=32000)
    p.add_argument("--workers", type=int, default=3)
    p.add_argument("--interval", type=float, default=5.0)
    p.add_argument("--force", action="store_true")
    args = p.parse_args(argv)
    src = args.rubrics if args.rubrics.is_absolute() else ROOT / args.rubrics
    out_dir = args.out or ROOT / "rubrics" / f"{src.name}+{args.model.split('/')[-1].lower()}"
    out_dir = out_dir if out_dir.is_absolute() else ROOT / out_dir
    out_dir.mkdir(parents=True, exist_ok=True)

    todo = []
    for task in task_dirs(args.exam_config):
        if args.tasks and task.name not in args.tasks:
            continue
        f = src / f"{task.name}.json"
        inputs = judge_inputs(task)
        if inputs is None or not f.exists() or ((out_dir / f.name).exists() and not args.force):
            continue
        todo.append((task, inputs, json.loads(f.read_text())))
    print(f"{len(todo)} guides to review with {args.model} -> {out_dir.relative_to(ROOT)}", flush=True)

    gate, next_at = threading.Lock(), [0.0]

    def one(item):
        task, inputs, rec = item
        with gate:
            time.sleep(max(0.0, next_at[0] - time.time()))
            next_at[0] = time.time() + args.interval
        user = (task_context(inputs) + "\n\n=== Grading guide to audit ===\n"
                + json.dumps(rec["guide"], ensure_ascii=False, indent=1) + "\n\nAudit the guide and return JSON.")
        review, info = call(args.model, inputs, args.max_tokens, system=SYSTEM, user=user)
        revised = review.get("revised_guide") if review.get("verdict") == "revise" else None
        problems = check(revised, inputs["max_points"]) if isinstance(revised, dict) else []
        guide = revised if isinstance(revised, dict) and not problems else rec["guide"]
        out = {"task": task.name, "model": rec.get("model"), "reviewer": args.model,
               "reviewed_at": time.strftime("%Y-%m-%dT%H:%M:%S"), "max_points": inputs["max_points"],
               "checks": rec.get("checks", []), "guide": guide, "original_guide": rec["guide"],
               "review": {k: v for k, v in review.items() if k != "revised_guide"},
               "revision_used": guide is not rec["guide"], "revision_checks": problems} | {"review_call": info}
        (out_dir / f"{task.name}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
        return task.name, review, out

    failed = 0
    with cf.ThreadPoolExecutor(args.workers) as ex:
        for fut in cf.as_completed([ex.submit(one, it) for it in todo]):
            try:
                name, review, out = fut.result()
                issues = review.get("issues") or []
                major = sum(i.get("severity") == "major" for i in issues)
                kinds = ",".join(str(i.get("problem")) for i in issues if i.get("severity") == "major")
                print(f"  {review.get('verdict', '?'):6s} {name}  issues {len(issues)} (major {major}: {kinds or '-'})"
                      f"  {'revision used' if out['revision_used'] else ''}"
                      f"{'; revision rejected: ' + '; '.join(out['revision_checks']) if out['revision_checks'] else ''}",
                      flush=True)
            except RuntimeError as e:
                failed += 1
                print(f"  FAIL {type(e).__name__}: {str(e)[:80]}", flush=True)
    print(f"done: {len(todo) - failed} reviewed, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
