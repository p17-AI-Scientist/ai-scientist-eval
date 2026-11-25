"""Build a copy of the core-dev tasks whose LLM judge already uses the grading guides.

    python baselines/guided_tasks.py            # -> tasks/core-dev-guided (gitignored)
    uv run harbor run -c configs/baselines/common.yaml -c configs/baselines/<model>.yaml \\
        -c configs/exams/core_dev_guided.yaml

New runs on this copy are graded exactly as regrade.py regrades old ones: each LLM-judged task's
tests/judge.toml gets its guide from rubrics/<name>/<task>.json appended to the criterion (same
code, regrade.write_judge_toml). Everything else is copied unchanged, and task names stay the same,
so results join with the difficulty table and with older runs. The copy restates exam content, so
it stays out of git; MANIFEST.json records the source and a hash of every guide used. Rebuild it
after editing a guide.
"""

import argparse
import hashlib
import json
import shutil
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from generate_rubrics import judge_inputs
from regrade import ROOT, write_judge_toml

SRC = ROOT.parent / "ai-scientist-dataset-item-choice" / "tasks" / "dev"
OUT = ROOT / "tasks" / "core-dev-guided"


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--src", type=Path, default=SRC, help="generated core-dev tasks")
    p.add_argument("--rubrics", type=Path, default=ROOT / "rubrics" / "glm-5.3+kimi-k3.1-pro")
    p.add_argument("--out", type=Path, default=OUT)
    args = p.parse_args(argv)
    rubrics = args.rubrics if args.rubrics.is_absolute() else ROOT / args.rubrics

    tmp = args.out.with_name(args.out.name + ".tmp")
    shutil.rmtree(tmp, ignore_errors=True)
    shutil.copytree(args.src, tmp)
    guided, missing = {}, []
    for task in sorted(t for t in tmp.iterdir() if (t / "task.toml").exists()):
        if judge_inputs(task) is None:
            continue  # checked by code, no LLM judge
        f = rubrics / f"{task.name}.json"
        rec = json.loads(f.read_text()) if f.exists() else None
        if rec is None or rec.get("checks"):
            missing.append(task.name)
            continue
        src = task / "tests" / "judge.toml"
        write_judge_toml(src, src, rec["guide"])
        guided[task.name] = hashlib.sha256(json.dumps(rec["guide"], sort_keys=True).encode()).hexdigest()[:16]
    if missing:
        shutil.rmtree(tmp)
        sys.exit(f"{len(missing)} LLM-judged tasks have no usable guide: {missing}")
    manifest = {"built": time.strftime("%Y-%m-%dT%H:%M:%S"), "src": str(args.src.resolve()),
                "rubrics": str(rubrics.relative_to(ROOT)), "guides": guided}
    (tmp / "MANIFEST.json").write_text(json.dumps(manifest, indent=1) + "\n")
    shutil.rmtree(args.out, ignore_errors=True)
    tmp.rename(args.out)
    n = sum(1 for t in args.out.iterdir() if (t / "task.toml").exists())
    print(f"{n} tasks -> {args.out.relative_to(ROOT)}; {len(guided)} with guides, {n - len(guided)} code-checked")
    return 0


if __name__ == "__main__":
    sys.exit(main())
