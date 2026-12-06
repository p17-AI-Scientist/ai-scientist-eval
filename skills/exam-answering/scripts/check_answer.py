#!/usr/bin/env python3
"""Check answer files before you finish a question part. Python standard library only.

Usage:
    python3 check_answer.py /app/answers/A.json [/app/answers/B.md ...]
    python3 check_answer.py /app/answers/A.json --labels 1,2,3,4
    python3 check_answer.py /app/answers/A.json --choices true,false

It finds problems that make a correct answer get 0 points: a missing or empty
file, JSON that does not parse, a wrong top-level shape, labels or choices that
are not in the question. It does not check if the answer is correct.
Exit code 0: no problems. Exit code 1: at least one problem.
"""

import argparse
import json
import sys
from pathlib import Path

JSON_SHAPES = {
    "selected": "a list of option labels, for example {\"selected\": [\"B\", \"D\"]}",
    "answers": "an object of label -> choice, for example {\"answers\": {\"1\": \"true\"}}",
}


def check_json(text: str, labels: list[str] | None, choices: list[str] | None) -> list[str]:
    problems = []
    try:
        data = json.loads(text)
    except json.JSONDecodeError as exc:
        return [f"the JSON does not parse: {exc}"]
    if not isinstance(data, dict):
        return ["the top level must be a JSON object, not " + type(data).__name__]
    known = [k for k in data if k in JSON_SHAPES]
    if not known:
        problems.append(
            f"top-level keys {sorted(data)} are none of {sorted(JSON_SHAPES)}. "
            "Use exactly the format that the instruction gives."
        )
    if "selected" in data:
        selected = data["selected"]
        if not isinstance(selected, list):
            problems.append(f"'selected' must be {JSON_SHAPES['selected']}")
        else:
            if len(set(map(str, selected))) != len(selected):
                problems.append("'selected' has a label more than one time")
            if labels:
                unknown = [s for s in selected if str(s) not in labels]
                if unknown:
                    problems.append(f"labels {unknown} are not in the question labels {labels}")
    if "answers" in data:
        answers = data["answers"]
        if not isinstance(answers, dict):
            problems.append(f"'answers' must be {JSON_SHAPES['answers']}")
        else:
            if labels:
                unknown = [k for k in answers if k not in labels]
                missing = [k for k in labels if k not in answers]
                if unknown:
                    problems.append(f"keys {unknown} are not in the question labels {labels}")
                if missing:
                    problems.append(f"no answer for labels {missing}")
            if choices:
                bad = {k: v for k, v in answers.items() if str(v) not in choices}
                if bad:
                    problems.append(f"values {bad} are not in the allowed choices {choices}")
    extra = [k for k in data if k not in JSON_SHAPES]
    if known and extra:
        problems.append(f"extra top-level keys {extra}: remove them unless the instruction asks for them")
    return problems


def check_markdown(text: str) -> list[str]:
    problems = []
    if len(text.split()) < 3:
        problems.append("the answer has fewer than 3 words: give the result and the reasoning")
    if text.count("$$") % 2:
        problems.append("an odd number of '$$': a display formula is not closed")
    return problems


def check_file(path: Path, labels, choices) -> list[str]:
    if not path.is_file():
        return ["the file does not exist. Write it to exactly this path."]
    text = path.read_text(encoding="utf-8", errors="replace")
    if not text.strip():
        return ["the file is empty"]
    if path.suffix == ".json":
        return check_json(text, labels, choices)
    return check_markdown(text)


def split(value: str | None) -> list[str] | None:
    return [v.strip() for v in value.split(",") if v.strip()] if value else None


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("files", nargs="+", type=Path)
    parser.add_argument("--labels", help="comma-separated labels that the question uses, for example A,B,C or 1,2,3")
    parser.add_argument("--choices", help="comma-separated allowed values in 'answers', for example true,false")
    args = parser.parse_args(argv)
    status = 0
    for path in args.files:
        problems = check_file(path, split(args.labels), split(args.choices))
        if problems:
            status = 1
            print(f"PROBLEM {path}:")
            for problem in problems:
                print(f"  - {problem}")
        else:
            print(f"OK {path}")
    return status


if __name__ == "__main__":
    sys.exit(main())
