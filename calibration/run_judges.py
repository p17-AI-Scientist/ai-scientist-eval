#!/usr/bin/env python3
"""Grade the calibration items with candidate judges, using the task verifier's own judge code.

    set -a; . ./.env; set +a
    python calibration/run_judges.py qwen_3p8_27b_nothink gpt_oss_120b   # judges from judges.toml
    python calibration/run_judges.py --all                                # every judge
    python calibration/run_judges.py qwen_3p8_27b_nothink --dry-run       # show one judge prompt, no calls

Each item is graded by calibration/grade.py (a verbatim copy of the tasks' tests/grade.py):
same prompt, same JSON parsing, same retries and the median of JUDGE_SAMPLES samples.
Results are appended to calibration/results/<judge>.jsonl, one row per item (score or error).
A rerun skips items already graded with the same settings and retries failed ones.
The endpoint allows about 15 requests per minute per model: keep --workers low.
"""
import argparse
import hashlib
import importlib.util
import json
import os
import sys
import threading
import time
import tomllib
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
RESULTS = HERE / "results"
GRADE_PY = HERE / "grade.py"


def load_grade():
    spec = importlib.util.spec_from_file_location("task_grade", GRADE_PY)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load_jsonl(p: Path) -> list[dict]:
    return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()] if p.exists() else []


def load_judges() -> dict[str, dict]:
    cfg = tomllib.loads((HERE / "judges.toml").read_text(encoding="utf-8"))
    return {name: cfg["defaults"] | j for name, j in cfg["judges"].items()}


def public_settings(judge: dict) -> dict:
    """The settings that define a judge (no API key); their hash marks results as current."""
    keys = ("model", "base_url", "samples", "temperature", "max_tokens", "thinking")
    s = {k: judge[k] for k in keys}
    s["grade_py_sha256"] = hashlib.sha256(GRADE_PY.read_bytes()).hexdigest()
    return s


def settings_sha(judge: dict) -> str:
    return hashlib.sha256(json.dumps(public_settings(judge), sort_keys=True).encode()).hexdigest()[:16]


def verifier_env(judge: dict) -> dict:
    """The environment the Harbor verifier would get for this judge."""
    return {"JUDGE_BASE_URL": judge["base_url"], "JUDGE_API_KEY": os.environ.get(judge["api_key_env"], ""),
            "JUDGE_MODEL": judge["model"], "JUDGE_SAMPLES": str(judge["samples"]),
            "JUDGE_TEMPERATURE": str(judge["temperature"]), "JUDGE_MAX_TOKENS": str(judge["max_tokens"]),
            "JUDGE_THINKING": "true" if judge["thinking"] else "false"}


def load_items(only: Path | None) -> list[dict]:
    items = load_jsonl(HERE / "items.jsonl")
    if only:
        ids = {l.split("#")[0].strip() for l in only.read_text().splitlines()} - {""}
        items = [it for it in items if it["item_id"] in ids]
    return items


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("judges", nargs="*", help="judge names from judges.toml")
    ap.add_argument("--all", action="store_true", help="every judge in judges.toml")
    ap.add_argument("--only", type=Path, help="file of item ids, e.g. calibration/samples/review_me.txt")
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--dry-run", action="store_true", help="print the first item's judge prompt and stop")
    args = ap.parse_args(argv)

    grade = load_grade()
    judges = load_judges()
    names = list(judges) if args.all else args.judges
    unknown = [n for n in names if n not in judges]
    if not names or unknown:
        print(f"unknown or no judges: {unknown or '-'}; choose from: {', '.join(judges)}", file=sys.stderr)
        return 2
    items = load_items(args.only)
    if args.dry_run:
        for m in grade.judge_messages(items[0]["question"], items[0]["response"]):
            print(f"--- {m['role']}\n{m['content']}")
        return 0

    RESULTS.mkdir(exist_ok=True)
    lock = threading.Lock()
    failed_judges = 0
    for name in names:
        judge, sha = judges[name], settings_sha(judges[name])
        out = RESULTS / f"{name}.jsonl"
        done = {r["item_id"] for r in load_jsonl(out) if r.get("settings_sha") == sha and "score" in r}
        todo = [it for it in items if it["item_id"] not in done]
        print(f"== {name} ({judge['model']}): {len(todo)} to grade, {len(done)} already graded")
        if not todo:
            continue
        try:
            settings = grade.judge_settings(verifier_env(judge))
        except grade.JudgeError as error:
            print(f"   skipped: {error} (set {judge['api_key_env']})")
            failed_judges += 1
            continue
        counts = {"ok": 0, "error": 0}

        def run(it):
            t0 = time.time()
            row = {"item_id": it["item_id"], "judge": name, "settings_sha": sha, "settings": public_settings(judge),
                   "response_sha256": it["response_sha256"]}
            try:
                res = grade.grade_llm_judge(it["question"], it["response"], settings)
                row |= {"score": res["score"], "samples": res["judge"]["samples"]}
            except grade.JudgeError as error:
                row |= {"error": error.code, "detail": str(error)}
            row |= {"latency_seconds": round(time.time() - t0, 2), "time": time.strftime("%Y-%m-%dT%H:%M:%S")}
            with lock:
                with out.open("a", encoding="utf-8") as f:
                    f.write(json.dumps(row, ensure_ascii=False) + "\n")
                counts["ok" if "score" in row else "error"] += 1
                status = f"{row['score']:g}/{it['question']['max_points']:g}" if "score" in row else row["error"]
                print(f"   [{sum(counts.values())}/{len(todo)}] {it['item_id']}: {status} ({row['latency_seconds']:.0f} s)")

        with ThreadPoolExecutor(args.workers) as pool:
            list(pool.map(run, todo))
        print(f"   done: {counts['ok']} graded, {counts['error']} failed (rerun to retry)")
    return 1 if failed_judges else 0


if __name__ == "__main__":
    raise SystemExit(main())
