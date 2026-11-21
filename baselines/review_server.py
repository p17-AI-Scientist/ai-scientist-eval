#!/usr/bin/env python3
"""Local page to go over the trials that lost points: question, reference, judge, answer, trajectory.

    uv run python baselines/review_server.py            # then open http://127.0.0.1:8767

Runs only on this machine (binds to 127.0.0.1); modelled on eth-exam-bench's
tools/judge_review_server.py. Reads every Harbor job in jobs/ (trial folders with a result.json).
Trials that never ran (Docker or setup errors, no verifier result) are left out.

Header filters: jobs (old-*, smoke*, sample-*, check*, figcheck-* are off by default), split
(core_dev_hard / core_dev_rest from configs/exams), exam, question type, outcome (no answer
file, answer scored 0, partial, full), "not labelled yet", sort by task or by score.

Left: the trial (job, score, outcome, tokens, finish reasons, answer-check record), the judge's
per-criterion scores and reasoning, the same task's other trials (click to jump), and the
labels. Right: the question with its figures, the reference solution, the answer file(s), and
the agent's trajectory (reasoning, tool calls, tool output) folded.

Labels say why a trial lost points (calculation, concept, misread, ...). They are appended to
baselines/failure_labels.jsonl (latest entry per trial wins) and hold only ids, labels and
your note, so their counts can be summarised without looking at exam text.
Keys: j / k (or arrows) next / previous, 1-9 toggle a label, s save, u clear, n focus the note.
"""
import argparse
import json
import mimetypes
import re
import threading
import time
import tomllib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import ClassVar
from urllib.parse import parse_qs, urlparse

ROOT = Path(__file__).resolve().parent.parent
JOBS = ROOT / "jobs"
EXAMS = ROOT / "configs" / "exams"
LABELS_FILE = ROOT / "baselines" / "failure_labels.jsonl"
SPLITS = {"hard": EXAMS / "core_dev_hard.yaml", "rest": EXAMS / "core_dev_rest.yaml"}
OFF_BY_DEFAULT = re.compile(r"^(old-|smoke|sample-|check|figcheck-)")
LABELS = [
    ("calculation", "right method, arithmetic or algebra slip"),
    ("concept", "wrong method or misconception"),
    ("misread", "misread the question or answered another one"),
    ("incomplete", "skipped or truncated sub-parts"),
    ("format", "right idea, wrong answer format or encoding"),
    ("figure", "did not use or misread the figure"),
    ("budget", "ran out of output budget, no or cut answer"),
    ("judge", "judge graded wrongly"),
    ("reference", "reference solution or answer key is wrong"),
]
MAX_TEXT = 200_000  # characters shown per file / tool output

_lock = threading.Lock()


def read_text(path: Path, limit: int = MAX_TEXT) -> str:
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""
    return text if len(text) <= limit else text[:limit] + f"\n\n[... cut, {len(text):,} characters in total]"


def load_json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def split_names() -> dict[str, set[str]]:
    out = {}
    for name, path in SPLITS.items():
        if path.exists():
            out[name] = set(re.findall(r"^\s+- ([\w.-]+)\s*(?:#.*)?$", path.read_text(), re.MULTILINE))
    return out


_tasks: dict[str, dict] = {}


def task_info(path: Path) -> dict:
    """Metadata of a task folder (cached)."""
    key = str(path)
    if key not in _tasks:
        meta = {}
        try:
            meta = tomllib.loads((path / "task.toml").read_text()).get("metadata", {})
        except (OSError, ValueError):
            pass
        images = sorted(p.name for p in (path / "environment" / "images").glob("*") if p.is_file()) \
            if (path / "environment" / "images").is_dir() else []
        _tasks[key] = {"dir": path.name, "path": key, "exam": meta.get("exam", "?"),
                       "type": meta.get("question_type", "?"), "max_points": meta.get("max_points"),
                       "images": images}
    return _tasks[key]


def answer_files(trial: Path) -> list[Path]:
    app = trial / "artifacts" / "app"
    if not app.is_dir():
        return []
    return sorted(p for p in app.rglob("*") if p.is_file() and "images" not in p.relative_to(app).parts)


def outcome(score: float, wrote: bool) -> str:
    if not wrote:
        return "no answer"
    return "zero" if score == 0 else "partial" if score < 1 else "full"


def load_trials() -> dict[str, dict]:
    """Every trial that reached the verifier (or failed with an agent error), keyed job|trial."""
    trials = {}
    splits = split_names()
    for result_path in sorted(JOBS.glob("*/*/result.json")):
        trial, job = result_path.parent, result_path.parent.parent.name
        r = load_json(result_path)
        if not isinstance(r, dict):
            continue
        exc = (r.get("exception_info") or {}).get("exception_type")
        rewards = (r.get("verifier_result") or {}).get("rewards")
        if rewards is None and exc not in ("NonZeroAgentExitCodeError", "AgentTimeoutError"):
            continue  # never ran (Docker, setup, rate limit before any work): not the model's mistake
        tpath = Path(((r.get("config") or {}).get("task") or {}).get("path") or "")
        task = task_info(tpath if tpath.is_absolute() else (ROOT / tpath).resolve())
        score = float((rewards or {}).get("reward", 0) or 0)
        wrote = any(p.stat().st_size > 0 for p in answer_files(trial))
        check = load_json(trial / "agent" / "answer_check.json")
        trials[f"{job}|{trial.name}"] = {
            "key": f"{job}|{trial.name}", "job": job, "trial": trial.name, "dir": str(trial),
            "task": task["dir"], "task_path": task["path"], "exam": task["exam"], "type": task["type"],
            "split": next((s for s, names in splits.items() if task["dir"] in names), ""),
            "score": score, "outcome": outcome(score, wrote), "exception": exc,
            "reminded": bool(check and check.get("reminded")),
            "model": next(iter((r.get("agent_result") or {}).get("model_usage") or {}), ""),
            "out_tokens": (r.get("agent_result") or {}).get("n_output_tokens"),
        }
    return trials


def opencode_steps(trial: Path) -> dict:
    """Finish reasons and token counts per model call, from opencode's event log."""
    reasons, reasoning_tokens = [], 0
    log = trial / "agent" / "opencode.txt"
    if log.exists():
        for line in log.read_text(errors="replace").splitlines():
            try:
                e = json.loads(line)
            except ValueError:
                continue
            p = e.get("part") or {}
            if p.get("type") == "step-finish" or e.get("type") == "step_finish":
                reasons.append(p.get("reason"))
                reasoning_tokens += ((p.get("tokens") or {}).get("reasoning") or 0)
    return {"calls": len(reasons), "length_stops": reasons.count("length"), "reasoning_tokens": reasoning_tokens}


def trajectory(trial: Path) -> list[dict]:
    t = load_json(trial / "agent" / "trajectory.json") or {}
    out = []
    for s in t.get("steps", []):
        results = {o.get("source_call_id"): o.get("content") for o in ((s.get("observation") or {}).get("results") or [])}
        calls = []
        for c in s.get("tool_calls") or []:
            content = results.get(c.get("tool_call_id"))
            if not isinstance(content, str):
                content = json.dumps(content, ensure_ascii=False, indent=1) if content is not None else ""
            calls.append({"name": c.get("function_name"), "args": json.dumps(c.get("arguments"), ensure_ascii=False, indent=1),
                          "output": content[:20_000] + ("\n[... cut]" if len(content) > 20_000 else "")})
        out.append({"source": s.get("source"), "message": (s.get("message") or "")[:MAX_TEXT],
                    "reasoning": (s.get("reasoning_content") or "")[:MAX_TEXT], "calls": calls,
                    "tokens": (s.get("metrics") or {}).get("completion_tokens")})
    return out


def judge_samples(output: str) -> list[dict] | None:
    """Split the judge output ("--- sample N ---" + JSON per sample) into {criterion: {score, reasoning}}."""
    parts = [x for x in re.split(r"^--- \w+ \d+ ---\s*$", output or "", flags=re.MULTILINE) if x.strip()]
    try:
        samples = [json.loads(x) for x in parts]
    except ValueError:
        return None
    return samples if samples and all(isinstance(x, dict) for x in samples) else None


def judge(details: Path) -> list[dict]:
    d = load_json(details) or {}
    out = []
    for name, v in d.items():
        if not isinstance(v, dict):
            continue
        samples = judge_samples(v.get("judge_output") or "")
        criteria = []
        for c in v.get("criteria") or []:
            row = {k: c.get(k) for k in ("name", "value", "raw", "weight", "description", "reasoning", "agreement")}
            if samples:  # every sample's score and reasoning for this criterion
                row["samples"] = [x.get(c.get("name")) or {} for x in samples]
            criteria.append(row)
        out.append({"name": name, "kind": v.get("kind"), "score": v.get("score"),
                    "model": (v.get("judge") or {}).get("model"), "criteria": criteria,
                    "guard": v.get("guard"), "guard_samples": [x.get("guard") or {} for x in samples] if samples else [],
                    "output": "" if samples else (v.get("judge_output") or "")[:MAX_TEXT]})
    return out


def item(t: dict) -> dict:
    trial, task = Path(t["dir"]), Path(t["task_path"])
    r = load_json(trial / "result.json") or {}
    return t | {
        "instruction": read_text(task / "instruction.md"),
        "reference": read_text(task / "tests" / "reference.md"),
        "images": task_info(task)["images"],
        "answers": [{"name": p.relative_to(trial / "artifacts" / "app").as_posix(), "text": read_text(p)}
                    for p in answer_files(trial)],
        "judge": judge(trial / "verifier" / "reward-details.json"), "steps": opencode_steps(trial), "trajectory": trajectory(trial),
        "answer_check": load_json(trial / "agent" / "answer_check.json"),
        "exception_message": (r.get("exception_info") or {}).get("exception_message", "")[:5000],
        "guides": [load_json(f) for f in sorted((ROOT / "rubrics").glob(f"*/{t['task']}.json"))],
        "regrades": [{"name": d.name.removeprefix("regrade-"), "score": (load_json(d / t["job"] / t["trial"] / "reward.json") or {}).get("reward"),
                      "judge": judge(d / t["job"] / t["trial"] / "reward-details.json")} for d in sorted(JOBS.glob("regrade-*"))
                     if (d / t["job"] / t["trial"] / "reward.json").exists()],
    }


def load_labels() -> dict[str, dict]:
    out = {}
    if LABELS_FILE.exists():
        for line in LABELS_FILE.read_text(encoding="utf-8").splitlines():
            if line.strip():
                d = json.loads(line)
                if d.get("clear"):
                    out.pop(d["key"], None)
                else:
                    out[d["key"]] = d
    return out


class Handler(BaseHTTPRequestHandler):
    trials: ClassVar[dict[str, dict]] = {}
    labels: ClassVar[dict[str, dict]] = {}

    def log_message(self, *a):
        pass

    def send(self, body: bytes, ctype: str, code: int = 200):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def json(self, obj, code=200):
        self.send(json.dumps(obj, ensure_ascii=False).encode(), "application/json; charset=utf-8", code)

    def do_GET(self):
        u = urlparse(self.path)
        qs = {k: v[0] for k, v in parse_qs(u.query).items()}
        if u.path == "/":
            return self.send(PAGE.encode(), "text/html; charset=utf-8")
        if u.path == "/api/list":
            rows = [{k: t[k] for k in ("key", "job", "task", "exam", "type", "split", "score", "outcome", "reminded")}
                    | {"labels": (self.labels.get(k) or {}).get("labels", [])} for k, t in self.trials.items()]
            return self.json({"items": rows, "labels": LABELS, "off_by_default": OFF_BY_DEFAULT.pattern})
        if u.path == "/api/item":
            t = self.trials.get(qs.get("key", ""))
            if not t:
                return self.json({"error": "unknown trial"}, 404)
            return self.json(item(t) | {"label": self.labels.get(t["key"])})
        if u.path == "/img":  # a figure of a task that one of the loaded trials ran
            t = self.trials.get(qs.get("key", ""))
            name = qs.get("f", "")
            if not t or name not in task_info(Path(t["task_path"]))["images"]:
                return self.json({"error": "not found"}, 404)
            p = Path(t["task_path"]) / "environment" / "images" / name
            return self.send(p.read_bytes(), mimetypes.guess_type(p.name)[0] or "application/octet-stream")
        self.json({"error": "not found"}, 404)

    def do_POST(self):
        if urlparse(self.path).path != "/api/label":
            return self.json({"error": "not found"}, 404)
        body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
        t = self.trials.get(body.get("key"))
        if not t:
            return self.json({"error": "unknown trial"}, 400)
        known = {name for name, _ in LABELS}
        labels = [x for x in body.get("labels") or [] if x in known]
        d = {"key": t["key"], "job": t["job"], "trial": t["trial"], "task": t["task"], "score": t["score"],
             "outcome": t["outcome"], "time": time.strftime("%Y-%m-%dT%H:%M:%S")}
        if body.get("clear"):
            d["clear"] = True
        else:
            d |= {"labels": labels, "note": str(body.get("note") or "")}
        with _lock:
            LABELS_FILE.parent.mkdir(parents=True, exist_ok=True)
            with LABELS_FILE.open("a", encoding="utf-8") as f:
                f.write(json.dumps(d, ensure_ascii=False) + "\n")
            if d.get("clear"):
                self.labels.pop(t["key"], None)
            else:
                self.labels[t["key"]] = d
        self.json({"ok": True})


PAGE = r"""<!doctype html>
<html><head><meta charset="utf-8"><title>Failure review</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/marked@12.0.2/marked.min.js"></script>
<style>
:root{--bg:#f6f6f4;--card:#fff;--ink:#1d1d1f;--mute:#6b6b70;--line:#e2e2e0;--ok:#1f7a3a;--bad:#b42318;--warn:#a15c00;--acc:#2f5bd3}
@media (prefers-color-scheme:dark){:root{--bg:#161618;--card:#1f1f22;--ink:#ececee;--mute:#9a9aa0;--line:#333338;--ok:#5cc27a;--bad:#ff7a6e;--warn:#e7a54a;--acc:#7c9cff}}
*{box-sizing:border-box}body{margin:0;font:14px/1.45 system-ui,sans-serif;background:var(--bg);color:var(--ink)}
header{display:flex;gap:8px;align-items:center;padding:8px 14px;border-bottom:1px solid var(--line);background:var(--card);position:sticky;top:0;z-index:2;flex-wrap:wrap}
header select,header button,header input,button{font:inherit;padding:3px 8px;border:1px solid var(--line);border-radius:6px;background:var(--bg);color:var(--ink)}
main{display:grid;grid-template-columns:minmax(380px,1fr) minmax(420px,1.3fr);gap:14px;padding:14px}
@media (max-width:900px){main{grid-template-columns:1fr}}
#right{position:sticky;top:110px;align-self:start;max-height:calc(100vh - 124px);overflow:auto}
.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:12px 14px;margin-bottom:12px}
h3{margin:0 0 6px;font-size:12px;text-transform:uppercase;letter-spacing:.04em;color:var(--mute)}
.txt{white-space:pre-wrap;word-wrap:break-word}.mute{color:var(--mute)}.sm{font-size:12px}
.chip{display:inline-block;padding:1px 7px;border-radius:99px;border:1px solid var(--line);margin:0 4px 4px 0;font-size:12px}
.chip.bad{color:var(--bad);border-color:var(--bad)}.chip.warn{color:var(--warn);border-color:var(--warn)}.chip.ok{color:var(--ok);border-color:var(--ok)}
.big{font-size:20px;font-weight:700}
table.t{border-collapse:collapse;width:100%;font-size:13px}table.t td,table.t th{border-top:1px solid var(--line);padding:4px 6px;text-align:left;vertical-align:top}
table.t td.n,table.t th.n{text-align:right;white-space:nowrap;font-variant-numeric:tabular-nums}
td.lo{color:var(--bad);font-weight:600}td.hi{color:var(--ok);font-weight:600}
tr.cur td{background:rgba(47,91,211,.10)}tr.jump{cursor:pointer}tr.jump:hover td{background:rgba(127,127,127,.08)}
details>summary{cursor:pointer;color:var(--mute);font-size:12px;text-transform:uppercase;letter-spacing:.04em}
details[open]>summary{margin-bottom:6px}
.md{word-wrap:break-word}.md pre{overflow:auto;background:var(--bg);padding:8px;border-radius:6px}.md code{font-size:12.5px}
.md p{margin:.4em 0}.md table{border-collapse:collapse}.md td,.md th{border:1px solid var(--line);padding:2px 6px}
.scroll{max-height:420px;overflow:auto}.code{white-space:pre-wrap;font:12px/1.4 ui-monospace,monospace;background:var(--bg);padding:6px;border-radius:6px;max-height:300px;overflow:auto}
.step{border-top:1px solid var(--line);padding:6px 0}.who{font-size:12px;font-weight:700;color:var(--acc)}
img.fig{max-width:100%;border:1px solid var(--line);border-radius:6px;margin:4px 0;background:#fff}
.lab label{display:inline-block;margin:0 10px 4px 0;white-space:nowrap}.lab kbd{margin-right:3px}
#jobs{width:100%}#jobs label{margin-right:10px;white-space:nowrap}
#stats{font-size:12px;width:100%}kbd{border:1px solid var(--line);border-radius:4px;padding:0 4px;font-size:12px}
</style></head><body>
<header>
 <span id="jobs"></span>
 <select id="split"><option value="">all splits</option><option>hard</option><option>rest</option></select>
 <select id="exam"><option value="">all exams</option></select>
 <select id="type"><option value="">all types</option></select>
 <select id="out"><option value="lost">lost points</option><option value="no answer">no answer</option><option value="zero">answer, 0</option><option value="partial">partial</option><option value="full">full</option><option value="">all</option></select>
 <label><input type="checkbox" id="unlab"> not labelled yet</label>
 <select id="sort"><option value="task">sort: task</option><option value="score">sort: score</option><option value="job">sort: job</option></select>
 <button id="prev">◀</button><span id="pos" class="mute">–</span><button id="next">▶</button>
 <span id="stats" class="mute"></span>
</header>
<main><div id="left"></div><div id="right"></div></main>
<script>
const $=s=>document.querySelector(s);let all=[],LABELS=[],list=[],i=0,cur=null;
const esc=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const fmt=x=>x==null?'–':(+x).toFixed(2).replace(/\.?0+$/,'');
async function J(u,o){const r=await fetch(u,o);return r.json()}
function math(el){if(window.renderMathInElement)renderMathInElement(el,{delimiters:[{left:'$$',right:'$$',display:true},{left:'$',right:'$',display:false},{left:'\\(',right:'\\)',display:false},{left:'\\[',right:'\\]',display:true}],throwOnError:false,ignoredTags:['textarea','script','style','code','pre'],ignoredClasses:['nomath']})}
function md(text){if(!window.marked)return `<div class="txt">${esc(text)}</div>`;const keep=[];
 const t=String(text).replace(/\$\$[\s\S]+?\$\$|\\\[[\s\S]+?\\\]|\\\([\s\S]+?\\\)|\$[^$\n]+?\$/g,m=>{keep.push(m);return `MATHX${keep.length-1}X`});
 let h=marked.parse(t.replace(/</g,'&lt;'));return `<div class="md">${h.replace(/MATHX(\d+)X/g,(_,n)=>esc(keep[n]))}</div>`}
const ochip=o=>`<span class="chip ${o==='full'?'ok':o==='partial'?'warn':'bad'}">${esc(o)}</span>`;
const jobsSel=()=>[...document.querySelectorAll('.jsel:checked')].map(x=>x.value);
function save_prefs(){localStorage.setItem('fr_prefs',JSON.stringify({jobs:jobsSel(),split:$('#split').value,exam:$('#exam').value,type:$('#type').value,out:$('#out').value,unlab:$('#unlab').checked,sort:$('#sort').value}))}
function filter(keepKey){save_prefs();const js=new Set(jobsSel()),sp=$('#split').value,ex=$('#exam').value,ty=$('#type').value,o=$('#out').value;
 list=all.filter(t=>js.has(t.job)&&(!sp||t.split===sp)&&(!ex||t.exam===ex)&&(!ty||t.type===ty)&&(o===''||(o==='lost'?t.outcome!=='full':t.outcome===o))&&(!$('#unlab').checked||!t.labels.length));
 const s=$('#sort').value;
 list.sort((a,b)=>s==='score'?a.score-b.score||a.task.localeCompare(b.task):s==='job'?a.job.localeCompare(b.job)||a.task.localeCompare(b.task):a.task.localeCompare(b.task,undefined,{numeric:true})||a.job.localeCompare(b.job)||a.key.localeCompare(b.key));
 i=keepKey?Math.max(0,list.findIndex(x=>x.key===keepKey)):0;stats();show()}
function stats(){const c={};let n=0;for(const t of list){for(const l of t.labels){c[l]=(c[l]||0)+1}if(t.labels.length)n++}
 const tasks=new Set(list.map(t=>t.task)).size;
 $('#stats').textContent=`${list.length} trials over ${tasks} tasks · labelled ${n}`+(n?' · '+Object.entries(c).sort((a,b)=>b[1]-a[1]).map(([k,v])=>`${k} ${v}`).join(', '):'')}
const sc=x=>x==null?'':`<span class="chip ${+x===0?'bad':+x>=1?'ok':'warn'}">${fmt(x)}</span>`;
function judgeCards(js,title){let h='';for(const j of js){h+=`<div class="card"><h3>${title}: ${esc(j.name)} <span class="mute">(${esc(j.kind)}${j.model?', '+esc(j.model.split('/').pop()):''})</span></h3><div class="big">${fmt(j.score)}</div>`;
  for(const c of j.criteria){const ss=c.samples||[];
   h+=`<div class="step"><div style="display:flex;justify-content:space-between;gap:8px;align-items:baseline"><b>${esc(c.name)}</b><span>${ss.length?'<span class="mute sm">samples </span>'+ss.map(x=>sc(x.score)).join(''):''}<b class="${c.value===0?'lo':c.value>=1?'hi':''}" style="margin-left:6px">${fmt(c.value)}</b>${c.weight!=null&&c.weight!==1?`<span class="mute sm"> ×${fmt(c.weight)}</span>`:''}</span></div>`;
   if(c.description)h+=`<details><summary>criterion</summary>${md(c.description)}</details>`;
   if(ss.length)h+=ss.map((x,n)=>x.reasoning?`<div class="sm" style="margin-top:4px"><span class="mute">sample ${n+1}</span> ${sc(x.score)}${md(x.reasoning)}</div>`:'').join('');
   else if(c.reasoning)h+=`<div class="sm">${md(typeof c.reasoning==='string'?c.reasoning:JSON.stringify(c.reasoning,null,1))}</div>`;
   h+='</div>'}
  const gs=j.guard_samples||[];
  if((j.guard&&j.guard.flagged)||gs.some(x=>/^(fail|flag|yes|true|1)/i.test(String(x.score))))h+=`<div class="step"><span class="chip bad">guard flagged</span>${md((j.guard||{}).reasoning||'')}</div>`;
  if(gs.length)h+=`<details><summary>guard (answer-tampering check)</summary>${gs.map((x,n)=>`<div class="sm"><span class="mute">sample ${n+1}</span> ${esc(x.score)} ${md(x.reasoning||'')}</div>`).join('')}</details>`;
  if(j.output)h+=`<details><summary>judge output</summary><div class="txt sm scroll nomath">${esc(j.output)}</div></details>`;h+='</div>'}
return h}
function renderLeft(){const d=cur;
 let h=`<div class="card"><div style="display:flex;justify-content:space-between;gap:8px;align-items:baseline"><div><b>${esc(d.task)}</b><br><span class="mute sm">${esc(d.exam)} · ${esc(d.type)} · ${esc(d.split||'no split')}</span></div><div class="big">${fmt(d.score)}</div></div>
  <div style="margin-top:6px">${ochip(d.outcome)}<span class="chip">${esc(d.job)}</span><span class="chip">${esc(d.trial)}</span>
  ${d.steps.length_stops?`<span class="chip warn">${d.steps.length_stops} call(s) hit the output limit</span>`:''}
  ${d.answer_check&&d.answer_check.reminded?`<span class="chip warn">reminded · answer after: ${d.answer_check.answer_after?'yes':'no'}</span>`:''}
  ${d.exception&&d.exception!=='NonZeroAgentExitCodeError'?`<span class="chip bad">${esc(d.exception)}</span>`:''}</div>
  <div class="mute sm">${esc(d.model)} · ${d.steps.calls} model calls · ${d.out_tokens??'?'} output + ${d.steps.reasoning_tokens} reasoning tokens</div></div>`;
 // labels
 const L=new Set((d.label||{}).labels||[]);
 h+=`<div class="card lab"><h3>why points were lost</h3>${LABELS.map(([n,desc],k)=>`<label title="${esc(desc)}"><input type="checkbox" class="lsel" value="${esc(n)}" ${L.has(n)?'checked':''}><kbd>${k+1}</kbd>${esc(n)}</label>`).join('')}
  <div style="display:flex;gap:6px;margin-top:4px"><input id="note" placeholder="note (n)" style="flex:1" value="${esc((d.label||{}).note||'')}"><button id="save">save <kbd>s</kbd></button><button id="clear">clear <kbd>u</kbd></button></div>
  <div id="saved" class="mute sm">${d.label?'saved '+esc(d.label.time):''}</div></div>`;
 // judge
 h+=judgeCards(d.judge,'judge');
 for(const r of d.regrades||[])h+=judgeCards(r.judge,'regrade '+esc(r.name)+' · was '+fmt(d.score));
 if(!d.judge.length)h+=`<div class="card mute">no judge details (the verifier did not run)</div>`;
 // same task
 const same=all.filter(t=>t.task===d.task).sort((a,b)=>a.job.localeCompare(b.job)||a.key.localeCompare(b.key));
 h+=`<div class="card"><h3>all trials of this task (${same.length})</h3><table class="t">`+same.map(t=>`<tr class="jump ${t.key===d.key?'cur':''}" data-k="${esc(t.key)}"><td>${esc(t.job)}</td><td>${ochip(t.outcome)}${t.reminded?'<span class="chip warn">reminded</span>':''}${t.labels.map(l=>`<span class="chip">${esc(l)}</span>`).join('')}</td><td class="n ${t.score===0?'lo':t.score===1?'hi':''}">${fmt(t.score)}</td></tr>`).join('')+'</table></div>';
 if(d.exception_message)h+=`<div class="card"><details><summary>exception message</summary><div class="txt sm scroll nomath">${esc(d.exception_message)}</div></details></div>`;
 $('#left').innerHTML=h;math($('#left'));
 document.querySelectorAll('tr.jump').forEach(r=>r.onclick=()=>jump(r.dataset.k));
 $('#save').onclick=()=>saveLabel(false);$('#clear').onclick=()=>saveLabel(true)}
function renderTraj(steps){return steps.map(s=>`<div class="step"><div class="who">${esc(s.source)}${s.tokens?` <span class="mute sm">${s.tokens} tokens</span>`:''}</div>
 ${s.reasoning?`<details><summary>reasoning (${s.reasoning.length.toLocaleString()} chars)</summary><div class="txt sm scroll">${esc(s.reasoning)}</div></details>`:''}
 ${s.message?`<div class="txt sm">${esc(s.message.length>4000&&s.source==='user'?s.message.slice(0,4000)+' […]':s.message)}</div>`:''}
 ${s.calls.map(c=>`<details><summary>${esc(c.name)}</summary><div class="code nomath">${esc(c.args)}</div>${c.output?`<div class="mute sm">output</div><div class="code nomath">${esc(c.output)}</div>`:''}</details>`).join('')}</div>`).join('')}
function renderRight(){const d=cur;
 let h=`<div class="card"><h3>question</h3>${md(d.instruction)}${d.images.map(f=>`<div class="mute sm">${esc(f)}</div><img class="fig" src="/img?key=${encodeURIComponent(d.key)}&f=${encodeURIComponent(f)}">`).join('')}</div>`;
 h+=`<div class="card"><details open><summary>reference solution</summary>${md(d.reference)}</details></div>`;
 for(const g of d.guides||[]){const G=g.guide||{};h+=`<div class="card"><details><summary>generated grading guide · ${esc((g.model||'').split('/').pop())}${g.checks&&g.checks.length?' · '+esc(g.checks.join('; ')):''}</summary>
  <table class="t"><tr><th>part</th><th class="n">pts</th><th>award if</th></tr>${(G.key_points||[]).map(k=>`<tr><td>${esc(k.part)}</td><td class="n">${fmt(k.points)}</td><td>${md(k.award_if||'')}</td></tr>`).join('')}</table>
  ${[['accepted variants (full credit)','accepted_variants'],['do not deduct for','do_not_deduct']].map(([t,f])=>(G[f]||[]).length?`<h3 style="margin-top:8px">${t}</h3><ul>${G[f].map(x=>`<li>${md(x)}</li>`).join('')}</ul>`:'').join('')}
  ${(G.deductions||[]).length?`<h3 style="margin-top:8px">deductions</h3><ul>${G.deductions.map(x=>`<li>${md(x.error||'')} <b>−${fmt(x.points)}</b></li>`).join('')}</ul>`:''}
  ${G.concerns?`<h3 style="margin-top:8px">concerns</h3>${md(G.concerns)}`:''}</details></div>`}
 h+=`<div class="card"><h3>answer file</h3>${d.answers.length?d.answers.map(a=>`<div class="mute sm">${esc(a.name)}</div>${a.text.trim()?md(a.text):'<span class="mute">(empty)</span>'}`).join('<hr>'):'<span class="chip bad">no answer file</span>'}</div>`;
 h+=`<div class="card"><details><summary>trajectory (${d.trajectory.length} steps)</summary>${renderTraj(d.trajectory)}</details></div>`;
 $('#right').innerHTML=h;math($('#right'));$('#right').scrollTop=0}
async function show(){if(!list.length){$('#left').innerHTML='<p class="mute">Nothing matches these filters.</p>';$('#right').innerHTML='';$('#pos').textContent='0/0';cur=null;return}
 i=(i+list.length)%list.length;$('#pos').textContent=`${i+1}/${list.length}`;
 cur=await J('/api/item?key='+encodeURIComponent(list[i].key));renderLeft();renderRight()}
async function jump(k){const n=list.findIndex(x=>x.key===k);if(n>=0){i=n;return show()}cur=await J('/api/item?key='+encodeURIComponent(k));$('#pos').textContent=`(outside filter)/${list.length}`;renderLeft();renderRight()}
async function saveLabel(clear){if(!cur)return;const labels=[...document.querySelectorAll('.lsel:checked')].map(x=>x.value);
 const res=await J('/api/label',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({key:cur.key,labels,note:$('#note').value,clear})});
 if(!res.ok){alert('Not saved: '+(res.error||'error'));return}
 for(const t of all)if(t.key===cur.key)t.labels=clear?[]:labels;cur=await J('/api/item?key='+encodeURIComponent(cur.key));stats();renderLeft();$('#saved').textContent=clear?'cleared':'saved'}
$('#prev').onclick=()=>{i--;show()};$('#next').onclick=()=>{i++;show()};
['#split','#exam','#type','#out','#unlab','#sort'].forEach(s=>$(s).onchange=()=>filter(cur&&cur.key));
document.addEventListener('keydown',e=>{const t=e.target;
 if(t.tagName==='TEXTAREA'||(t.tagName==='INPUT'&&t.type!=='checkbox')){if(e.key==='Escape')t.blur();else if(e.key==='Enter'){e.preventDefault();saveLabel(false)}return}
 if(t.tagName==='SELECT')return;const k=e.key;if(e.metaKey||e.ctrlKey||e.altKey)return;
 if(k==='j'||k==='ArrowRight'){i++;show()}else if(k==='k'||k==='ArrowLeft'){i--;show()}else if(k==='s')saveLabel(false);
 else if(k==='u')saveLabel(true);else if(k==='n'){e.preventDefault();$('#note').focus()}
 else if(/^[1-9]$/.test(k)){const b=document.querySelectorAll('.lsel')[+k-1];if(b)b.checked=!b.checked}});
(async()=>{const d=await J('/api/list');all=d.items;LABELS=d.labels;const off=new RegExp(d.off_by_default);let pr={};try{pr=JSON.parse(localStorage.getItem('fr_prefs')||'{}')}catch(e){}
 const jobs=[...new Set(all.map(t=>t.job))].sort(),want=new Set(pr.jobs&&pr.jobs.length?pr.jobs:jobs.filter(j=>!off.test(j)));
 const cnt=j=>all.filter(t=>t.job===j).length;
 $('#jobs').innerHTML='jobs: '+jobs.map(j=>`<label><input type="checkbox" class="jsel" value="${esc(j)}" ${want.has(j)?'checked':''}> ${esc(j)} <span class="mute sm">(${cnt(j)})</span></label>`).join('');
 [...new Set(all.map(t=>t.exam))].sort().forEach(s=>$('#exam').insertAdjacentHTML('beforeend',`<option>${esc(s)}</option>`));
 [...new Set(all.map(t=>t.type))].sort().forEach(s=>$('#type').insertAdjacentHTML('beforeend',`<option>${esc(s)}</option>`));
 for(const [s,v] of [['#split',pr.split],['#exam',pr.exam],['#type',pr.type],['#out',pr.out],['#sort',pr.sort]])if(v!=null)$(s).value=v;
 $('#unlab').checked=!!pr.unlab;document.querySelectorAll('.jsel').forEach(x=>x.onchange=()=>filter(cur&&cur.key));
 window.addEventListener('load',()=>{if(cur)renderRight()});filter()})();
</script></body></html>"""


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--port", type=int, default=8767)
    args = p.parse_args(argv)
    Handler.trials = load_trials()
    Handler.labels = load_labels()
    jobs = sorted({t["job"] for t in Handler.trials.values()})
    lost = sum(t["outcome"] != "full" for t in Handler.trials.values())
    print(f"{len(Handler.trials)} trials in {len(jobs)} jobs, {lost} lost points; "
          f"{len(Handler.labels)} labelled ({LABELS_FILE.relative_to(ROOT)})")
    print(f"open http://127.0.0.1:{args.port}   (Ctrl+C to stop)")
    ThreadingHTTPServer(("127.0.0.1", args.port), Handler).serve_forever()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
