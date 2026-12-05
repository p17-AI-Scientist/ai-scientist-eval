#!/usr/bin/env python3
"""Build the judge-calibration items from eth-exam-bench (one-off; the output is committed).

    python calibration/build_items.py [--bench ../eth-exam-bench] [--check]

Reads the calibration sample, the reference grades and the solver responses from eth-exam-bench and
writes one item per open-ended question, in the same shape the Harbor tasks grade:
  items.jsonl         question (question.json fields used by grade.py) + response + source
  human_grades.jsonl  reference points per item and grader ("claude", "me")
Checkbox questions are left out: Harbor grades them by answer key, never by the judge.
Problems are split into questions by their part markers ("A)", "(a)", "Task1", "PART A:", ...);
the response is split the same way. A response that cannot be split is kept whole and flagged
(response_split = "full"), so the judge sees the answers to the other questions as well.
--check prints every split for manual review instead of writing files.
"""
import argparse
import hashlib
import json
import re
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
SAMPLE = "experiments/judges/calibration/sample_v2.txt"
GRADES = "experiments/judges/calibration/human_grades.jsonl"
DATASET = "dataset/exam_problems_text_only.jsonl"
SCORES = "experiments/{experiment}/{dataset}/metrics/glm_5p3_flash/scores.jsonl"  # has the responses
REVIEW = "experiments/judges/calibration/sample_review_me.txt"  # answers picked for manual review


def load_jsonl(p: Path) -> list[dict]:
    return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]


def question_id(p: dict, label: str | None) -> str:
    """Harbor task id, e.g. advanced_algorithms-hs24-p1-qa (no -q<label> for single-question problems)."""
    base = f"{p['subject']}-{p['term'].lower()}-p{p['problem_number']}"
    return f"{base}-q{label.lower()}" if label else base


# Part markers at the start of a line. {L} is the escaped label.
QUESTION_MARKERS = [r"\({L}\)", r"{L}\)", r"Task ?{L}\b", r"{L}(?= \(\d)"]
SOLUTION_MARKERS = [r"PART {L}:", r"Task ?{L}\b", r"\({L}\)", r"{L}:"]
RESPONSE_MARKERS = [
    r"[#*_ \t>]*(?:Part|Question|Task|Gap|Teil)[ \t]*\(?{L}\)?(?![A-Za-z0-9])",
    r"[#*_ \t>]*\({L}\)",
    r"[#*_ \t>]*\[?{L}\]?[\)\.:](?![A-Za-z0-9])",
    r"[#*_ \t>]*{L}[ \t]*\*\*",
]


def split(text: str, labels: list[str], patterns: list[str], flags=0, partial=False) -> dict[str, tuple[int, int]] | None:
    """Spans of each label's section, found in order; None if any label is missing.

    Tries each marker pattern on its own (a document uses one style), first one that finds all labels wins.
    partial=True (cut-off responses): the longest run of leading labels found also counts; the
    labels after it are absent from the result.
    """
    best = []
    for pat in patterns:
        starts, pos = [], 0
        for lab in labels:
            rx = re.compile(r"(?m)^[ \t]*(?:" + pat.format(L=re.escape(lab)) + ")", flags)
            m = rx.search(text, pos)
            if not m:
                break
            starts.append((m.start(), m.end()))
            pos = m.end()
        if len(starts) == len(labels) or (partial and len(starts) > len(best)):
            best = starts
        if len(starts) == len(labels):
            break
    if not best or (len(best) < len(labels) and not partial):
        return None
    ends = [s for s, _ in best[1:]] + [len(text)]
    return {labels[i]: (best[i][1], ends[i]) for i in range(len(best))} | {"_pre": (0, best[0][0])}


def section(text: str, spans, lab: str) -> str:
    a, b = spans[lab]
    return text[a:b].strip().lstrip(":*").strip()


def part_rubric(rubric: str, part_max: float, part_text: str, all_texts: list[str]) -> str:
    """Rubric for one question: its max points, its grading notes, the exam-wide rules.

    A grading note belongs to the question whose text quotes it; a note no question quotes applies to all.
    """
    notes, rules, mode = [], [], None
    for l in rubric.splitlines():
        if l.startswith("Grading notes"):
            mode = "notes"
        elif l.startswith("Exam-wide rules"):
            mode = "rules"
        elif mode == "notes" and l.startswith("- "):
            notes.append(l)
        elif mode == "rules":
            rules.append(l)
    quoted = lambda n, t: n[2:].strip()[:60] in t
    notes = [n for n in notes if quoted(n, part_text) or not any(quoted(n, t) for t in all_texts)]
    out = [f"Maximum points: {part_max:g}."]
    if notes:
        out += ["Grading notes from the exam text:"] + notes
    if rules:
        out += ["Exam-wide rules (cover page):"] + rules
    return "\n".join(out)


def split_note(note: str, labels: list[str]) -> dict[str, str]:
    """Per-question pieces of a reference note written as 'A: ... B: ...' or 'a ...; b ...'.

    Each label is looked up on its own at a sentence start; a label the note never names gets the
    whole note. An 'Uncertain: ...' tail goes to every label it names.
    """
    if len(labels) <= 1:
        return {lab: note for lab in labels}
    unc = re.search(r"\s*Uncertain:.*$", note, re.S)
    body = note[: unc.start()] if unc else note
    starts = {}
    for lab in labels:
        m = re.search(rf"(?:^|(?<=[.;] ))(?:Task ?)?{re.escape(lab)}(?=[: ])", body)
        if m:
            starts[lab] = m.start()
    order = sorted(starts, key=starts.get)
    out = {}
    for lab in labels:
        if lab in starts:
            i = order.index(lab)
            end = starts[order[i + 1]] if i + 1 < len(order) else len(body)
            piece = body[starts[lab]: end].strip()
            out[lab] = re.sub(rf"^(?:Task ?)?{re.escape(lab)}:?\s*", "", piece)
        else:
            out[lab] = note
            continue
        # "Uncertain: B 1-2, c 0-0.5": a label is followed by its range
        if unc and re.search(rf"(?:^|[ ,;]){re.escape(lab)} (?=\d)", unc.group(0).strip()[10:]):
            out[lab] += " " + unc.group(0).strip()
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--bench", type=Path, default=HERE.parent.parent / "eth-exam-bench")
    ap.add_argument("--check", action="store_true", help="print the splits, write nothing")
    args = ap.parse_args(argv)
    bench = args.bench

    keys = [l.split("#")[0].strip() for l in (bench / SAMPLE).read_text().splitlines()]
    keys = [k for k in keys if k]
    problems = {p["id"]: p for p in load_jsonl(bench / DATASET)}
    grades: dict[str, dict[str, dict]] = defaultdict(dict)
    for d in load_jsonl(bench / GRADES):
        if d.get("clear"):
            grades[d["key"]].pop(d.get("grader", "me"), None)
        else:
            grades[d["key"]][d.get("grader", "me")] = d

    items, refs, skipped = [], [], []
    for key in keys:
        experiment, dataset, pid, sample = key.split("|")
        p = problems[pid]
        row = next(r for r in load_jsonl(bench / SCORES.format(experiment=experiment, dataset=dataset))
                   if r["id"] == pid and r["sample"] == int(sample))
        assert row["response_sha256"] == grades[key]["claude"]["response_sha256"], key
        parts = p["parts"] or [{"label": None, "max_points": p["max_points"], "type": p["problem_type"]}]
        labels = [x["label"] for x in parts if x["label"] is not None]
        open_labels = [x["label"] for x in parts if x["type"] == "open_ended"]
        if not open_labels:
            continue

        q, sol = p["question"], p["solution"] or ""
        context = (p.get("context") or "").strip()
        if labels:
            qs = split(q, labels, QUESTION_MARKERS)
            ss = split(sol, labels, SOLUTION_MARKERS)
            if ss is None and len(labels) > 1:  # first part unmarked, e.g. "(a)" missing but "(b)" present
                ss2 = split(sol, labels[1:], SOLUTION_MARKERS)
                if ss2:
                    ss = {labels[0]: (0, ss2["_pre"][1])} | ss2
            assert qs and ss, f"cannot split question/solution of {pid}"
            texts = {lab: section(q, qs, lab) for lab in labels}
            sols = {lab: section(sol, ss, lab) for lab in labels}
            preamble = "\n\n".join(x for x in [context, q[: qs["_pre"][1]].strip()] if x)
            # A note after the last question's "(N points)" applies to all questions: move it to the
            # preamble, as the dataset builder does ("You may assume the result of each part ...").
            last = labels[-1]
            m = re.search(r"\(\d+(?:\.\d+)? points?\)\n\n(.+)$", texts[last], re.S)
            if m:
                texts[last] = texts[last][: m.start(1)].strip()
                preamble = f"{preamble}\n\n{m.group(1).strip()}"
        else:
            texts, sols, preamble = {None: q.strip()}, {None: sol.strip()}, context

        resp = row["response"] or ""
        rs = split(resp, labels, RESPONSE_MARKERS) if len(labels) > 1 else None
        if rs is None and len(labels) > 1:
            rs = split(resp, labels, RESPONSE_MARKERS, re.I)
        if rs is None and len(labels) > 1 and row.get("finish_reason") == "length":
            # Cut off: the questions it never reached have no answer.
            rs = split(resp, labels, RESPONSE_MARKERS, partial=True) or split(
                resp, labels, RESPONSE_MARKERS, re.I, partial=True)
        ref = grades[key]
        notes = {g: split_note(ref[g].get("note", ""), list(ref[g]["parts"])) for g in ref}

        for x in parts:
            lab = x["label"]
            if x["type"] != "open_ended":
                continue
            ref_label = lab if lab is not None else "all"
            idx = labels.index(lab) if lab is not None else 0
            question = {
                "id": question_id(p, lab),
                "problem_id": pid,
                "subject": p["subject"],
                "year": p["year"],
                "term": p["term"],
                "problem_number": str(p["problem_number"]),
                "problem_title": p["problem_title"],
                "label": lab or "",
                "index": idx,
                "type": "open_ended",
                "max_points": float(x["max_points"]),
                "preamble": preamble,
                "context_questions": [{"label": l, "text": texts[l]} for l in labels[:idx]],
                "text": texts[lab],
                "reference_solution": sols[lab],
                "rubric": part_rubric(p["rubric"], float(x["max_points"]), texts[lab], list(texts.values())),
            }
            if rs and lab is not None:
                response, how = (section(resp, rs, lab), "part") if lab in rs else ("", "part")
            else:
                response, how = resp, ("single" if len(labels) <= 1 else "full")
            if not response.strip():
                # Harbor scores an empty answer 0 without asking the judge: nothing to calibrate.
                skipped.append(f"{question['id']} {experiment}: no answer (cut off)")
                continue
            item_id = f"{question['id']}__{experiment}__s{sample}"
            response_sha = hashlib.sha256(response.encode("utf-8")).hexdigest()
            items.append({
                "item_id": item_id,
                "question": question,
                "response": response,
                "response_split": how,
                "response_sha256": response_sha,
                "source": {"repo": "eth-exam-bench", "key": key, "response_sha256": row["response_sha256"],
                           "solver": experiment, "finish_reason": row.get("finish_reason")},
            })
            for g, d in ref.items():
                if ref_label not in d["parts"]:
                    continue
                refs.append({"item_id": item_id, "grader": g, "points": float(d["parts"][ref_label]),
                             "response_sha256": response_sha,
                             "note": notes[g].get(ref_label, ""), "time": d.get("time", ""),
                             "source": "eth-exam-bench " + GRADES})
            if args.check:
                print(f"\n=== {item_id}  [{how}]  max {x['max_points']}  ref {ref['claude']['parts'][ref_label]}")
                print("  TEXT :", question["text"][:160].replace("\n", " | "))
                print("  SOL  :", question["reference_solution"][:160].replace("\n", " | "))
                print("  RUBR :", question["rubric"].splitlines()[:3])
                print("  RESP :", response[:200].replace("\n", " | "), f"... ({len(response)} chars)")
                print("  NOTE :", refs[-1]["note"][:200] if refs and refs[-1]["item_id"] == item_id else "")

    for s in skipped:
        print("skipped:", s)
    if args.check:
        print(f"\n{len(items)} items; split: " + str({h: sum(i['response_split'] == h for i in items)
                                                     for h in ('part', 'single', 'full')}))
        return 0
    with (HERE / "items.jsonl").open("w", encoding="utf-8") as f:
        for it in items:
            f.write(json.dumps(it, ensure_ascii=False) + "\n")
    with (HERE / "human_grades.jsonl").open("w", encoding="utf-8") as f:
        for r in refs:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    # Review list: every question of the answers picked for manual review in eth-exam-bench.
    if (bench / REVIEW).exists():
        picked = {l.split("#")[0].strip() for l in (bench / REVIEW).read_text().splitlines()} - {""}
        (HERE / "samples").mkdir(exist_ok=True)
        ids = [it["item_id"] for it in items if it["source"]["key"] in picked]
        (HERE / "samples" / "review_me.txt").write_text(
            "# Manual check of Claude's reference grades: open-ended questions with a rubric, mid scores.\n"
            + "\n".join(ids) + "\n", encoding="utf-8")
        print(f"wrote samples/review_me.txt ({len(ids)} questions)")
    digest = hashlib.sha256((HERE / "items.jsonl").read_bytes()).hexdigest()[:12]
    print(f"wrote {len(items)} items (sha256 {digest}) and {len(refs)} reference grades")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
