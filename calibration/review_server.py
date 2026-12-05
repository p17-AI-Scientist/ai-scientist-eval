#!/usr/bin/env python3
"""Local page to grade calibration questions by hand and compare the judges' scores.

    python calibration/review_server.py            # then open http://127.0.0.1:8766

Runs only on this machine (binds to 127.0.0.1). One page per question (the unit a Harbor task grades).
Left: the grades (manual graders and selected judges; each judge's median and its samples), then one
card per selected judge with every sample's points and reasoning. Right: the question (preamble and
earlier questions folded), reference solution, rubric and the answer (Markdown + math, or raw).

Filters: judges to compare, sample (calibration/samples/*.txt), solver model, subject, "graded by all
selected judges", "not yet graded by me", sort by id or by the largest disagreement between the
selected judges. "blind" hides every judge and every other grader, so only your own column is shown.

Manual grades: pick who is grading ("grading as"), type the points, then "save" (s). Appended to
calibration/human_grades.jsonl (latest entry per question and grader wins; "clear" (u) removes it).
Keys: j / k (or arrows) next / previous, s save, u clear, p focus the points, n focus the note.
"""
import argparse
import json
import re
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

from run_judges import HERE, RESULTS, load_jsonl, load_judges, settings_sha

HUMAN = HERE / "human_grades.jsonl"
SAMPLES = HERE / "samples"
GRADERS = ("me", "claude")  # always offered; any other grader in the file is shown too
_lock = threading.Lock()


def load_samples() -> dict[str, set[str]]:
    return {p.stem: {l.split("#")[0].strip() for l in p.read_text().splitlines()} - {""}
            for p in sorted(SAMPLES.glob("*.txt"))}


def load_results(items: dict) -> tuple[dict[str, dict[str, dict]], list[dict]]:
    """item id -> judge -> latest result with the judge's current settings; and the judge list."""
    by_item: dict[str, dict[str, dict]] = {}
    info = []
    for name, judge in load_judges().items():
        sha, latest = settings_sha(judge), {}
        for r in load_jsonl(RESULTS / f"{name}.jsonl"):
            if r.get("settings_sha") == sha and r["item_id"] in items:
                if "score" in r or "score" not in latest.get(r["item_id"], {}):
                    latest[r["item_id"]] = r
        if not latest:
            continue
        for k, r in latest.items():
            by_item.setdefault(k, {})[name] = {
                "score": r.get("score"), "samples": r.get("samples", []), "error": r.get("detail"),
                "latency_seconds": r.get("latency_seconds"), "time": r.get("time"),
                "stale_answer": r.get("response_sha256") != items[k]["response_sha256"]}
        info.append({"name": name, "model": judge["model"], "graded": sum("score" in r for r in latest.values()),
                     "errors": sum("score" not in r for r in latest.values())})
    return by_item, info


def load_human() -> dict[str, dict[str, dict]]:
    out: dict[str, dict[str, dict]] = {}
    for d in load_jsonl(HUMAN):
        if d.get("clear"):
            out.get(d["item_id"], {}).pop(d["grader"], None)
        else:
            out.setdefault(d["item_id"], {})[d["grader"]] = d
    return out


class Handler(BaseHTTPRequestHandler):
    items: dict[str, dict] = {}
    results: dict[str, dict[str, dict]] = {}
    judges: list[dict] = []
    human: dict[str, dict[str, dict]] = {}
    samples: dict[str, set[str]] = {}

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
            graders = sorted(set(GRADERS) | {g for h in self.human.values() for g in h},
                             key=lambda g: (g not in GRADERS, g))
            return self.json({"judges": self.judges, "graders": graders, "samples": list(self.samples), "items": [
                {"key": k, "id": it["question"]["id"], "solver": it["source"]["solver"],
                 "subject": it["question"]["subject"], "max": it["question"]["max_points"],
                 "scores": {j: v["score"] for j, v in self.results.get(k, {}).items()},
                 "human": {g: d["points"] for g, d in self.human.get(k, {}).items()},
                 "in": [s for s, ks in self.samples.items() if k in ks]}
                for k, it in self.items.items()]})
        if u.path == "/api/item":
            it = self.items.get(qs.get("key", ""))
            if not it:
                return self.json({"error": "unknown item"}, 404)
            k = it["item_id"]
            return self.json(it | {"key": k, "judges": self.results.get(k, {}), "human": self.human.get(k, {})})
        self.json({"error": "not found"}, 404)

    def do_POST(self):
        if urlparse(self.path).path != "/api/human":
            return self.json({"error": "not found"}, 404)
        body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
        it = self.items.get(body.get("key"))
        grader = str(body.get("grader") or "")
        if not it or not re.fullmatch(r"[a-z0-9_-]{1,20}", grader):
            return self.json({"error": "unknown item or bad grader name"}, 400)
        d = {"item_id": it["item_id"], "grader": grader, "response_sha256": it["response_sha256"],
             "time": time.strftime("%Y-%m-%dT%H:%M:%S")}
        if body.get("clear"):
            d["clear"] = True
        else:
            mx = it["question"]["max_points"]
            try:
                pts = float(body.get("points"))
            except (TypeError, ValueError):
                return self.json({"error": "points: not a number"}, 400)
            if not 0 <= pts <= mx:
                return self.json({"error": f"points must be 0..{mx:g}"}, 400)
            d |= {"points": pts, "note": str(body.get("note") or "")}
        with _lock:
            with HUMAN.open("a", encoding="utf-8") as f:
                f.write(json.dumps(d, ensure_ascii=False) + "\n")
            mine = self.human.setdefault(it["item_id"], {})
            if d.get("clear"):
                mine.pop(grader, None)
            else:
                mine[grader] = d
        self.json({"ok": True})


PAGE = r"""<!doctype html>
<html><head><meta charset="utf-8"><title>Judge calibration</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/marked@12.0.2/marked.min.js"></script>
<style>
:root{--bg:#f6f6f4;--card:#fff;--ink:#1d1d1f;--mute:#6b6b70;--line:#e2e2e0;--ok:#1f7a3a;--bad:#b42318;--warn:#a15c00;--acc:#2f5bd3}
@media (prefers-color-scheme:dark){:root{--bg:#161618;--card:#1f1f22;--ink:#ececee;--mute:#9a9aa0;--line:#333338;--ok:#5cc27a;--bad:#ff7a6e;--warn:#e7a54a;--acc:#7c9cff}}
*{box-sizing:border-box}body{margin:0;font:14px/1.45 system-ui,sans-serif;background:var(--bg);color:var(--ink)}
header{display:flex;gap:10px;align-items:center;padding:8px 14px;border-bottom:1px solid var(--line);background:var(--card);position:sticky;top:0;z-index:2;flex-wrap:wrap}
header select,header button,header input{font:inherit;padding:4px 8px;border:1px solid var(--line);border-radius:6px;background:var(--bg);color:var(--ink)}
main{display:grid;grid-template-columns:minmax(380px,1fr) minmax(380px,1.15fr);gap:14px;padding:14px}
@media (max-width:900px){main{grid-template-columns:1fr}}
#right{position:sticky;top:96px;align-self:start;max-height:calc(100vh - 110px);overflow:auto}
.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:12px 14px;margin-bottom:12px}
h3{margin:0 0 6px;font-size:12px;text-transform:uppercase;letter-spacing:.04em;color:var(--mute)}
.txt{white-space:pre-wrap;word-wrap:break-word}.mute{color:var(--mute)}.sm{font-size:12px}
.chip{display:inline-block;padding:1px 7px;border-radius:99px;border:1px solid var(--line);margin:0 4px 4px 0;font-size:12px}
.chip.bad{color:var(--bad);border-color:var(--bad)}.chip.warn{color:var(--warn);border-color:var(--warn)}
.big{font-size:20px;font-weight:700}
table.t{border-collapse:collapse;width:100%;font-size:13px}table.t td,table.t th{border-top:1px solid var(--line);padding:4px 6px;text-align:left;vertical-align:top}
table.t td.n,table.t th.n{text-align:right;white-space:nowrap;font-variant-numeric:tabular-nums}
td.lo{color:var(--bad);font-weight:600}td.hi{color:var(--ok);font-weight:600}td.g{background:rgba(47,91,211,.07)}
input.pts{width:70px;font:inherit;padding:2px 4px;border:1px solid var(--acc);border-radius:5px;background:var(--bg);color:var(--ink);text-align:right}
details>summary{cursor:pointer;color:var(--mute);font-size:12px;text-transform:uppercase;letter-spacing:.04em}
details[open]>summary{margin-bottom:6px}
.md{word-wrap:break-word}.md pre{overflow:auto;background:var(--bg);padding:8px;border-radius:6px}.md code{font-size:12.5px}
.md p{margin:.4em 0}.md table{border-collapse:collapse}.md td,.md th{border:1px solid var(--line);padding:2px 6px}
.scroll{max-height:420px;overflow:auto}
.jname{font-weight:700}.jmodel{font-size:12px;color:var(--mute)}
#stats{font-size:12px;width:100%}kbd{border:1px solid var(--line);border-radius:4px;padding:0 4px;font-size:12px}
.jpick{width:100%}.jpick label{margin-right:8px;white-space:nowrap}
</style></head><body>
<header>
 <span class="jpick" id="jpick"></span>
 <select id="samp"><option value="">all questions</option></select>
 <select id="exp"><option value="">all solvers</option></select>
 <select id="subject"><option value="">all subjects</option></select>
 <label><input type="checkbox" id="allj"> graded by all selected</label>
 <label><input type="checkbox" id="unscored"> not graded by me yet</label>
 <label title="hide every judge and every other grader; only your own column is shown"><input type="checkbox" id="blind"> blind: hide all scores but mine</label>
 <select id="sort"><option value="id">sort: question</option><option value="dis">sort: largest disagreement</option></select>
 <button id="prev">◀</button><span id="pos" class="mute">–</span><button id="next">▶</button>
 <label>grading as <select id="grader"></select></label>
 <input id="note" placeholder="note (n)" size="22"><button id="save">save <kbd>s</kbd></button><button id="clear">clear <kbd>u</kbd></button>
 <span id="saved" class="mute sm"></span>
 <span id="stats" class="mute"></span>
</header>
<main><div id="left"></div><div id="right"></div></main>
<script>
const $=s=>document.querySelector(s);let all=[],judges=[],graders=[],list=[],i=0,cur=null,rawMode=localStorage.getItem('jc_raw')==='1';
const esc=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const fmt=x=>x==null?'–':(+x).toFixed(2).replace(/\.?0+$/,'');
async function J(u,o){const r=await fetch(u,o);return r.json()}
function math(el){if(window.renderMathInElement)renderMathInElement(el,{delimiters:[{left:'$$',right:'$$',display:true},{left:'$',right:'$',display:false},{left:'\\(',right:'\\)',display:false},{left:'\\[',right:'\\]',display:true}],throwOnError:false,ignoredTags:['textarea','script','style','code','pre'],ignoredClasses:['nomath']})}
// Markdown with math kept intact: math is swapped out before Markdown runs and put back after.
function md(text){if(!window.marked)return `<div class="txt">${esc(text)}</div>`;const keep=[];
 const t=String(text).replace(/\$\$[\s\S]+?\$\$|\\\[[\s\S]+?\\\]|\\\([\s\S]+?\\\)|\$[^$\n]+?\$/g,m=>{keep.push(m);return `MATHX${keep.length-1}X`});
 let h=marked.parse(t.replace(/</g,'&lt;'));return `<div class="md">${h.replace(/MATHX(\d+)X/g,(_,n)=>esc(keep[n]))}</div>`}
const blind=()=>$('#blind').checked;
const sel=()=>blind()?[]:[...document.querySelectorAll('.jsel:checked')].map(x=>x.value);
const me=()=>$('#grader').value;
function spread(it,js){const v=js.map(j=>it.scores[j]).filter(x=>x!=null);return v.length<2?0:(Math.max(...v)-Math.min(...v))/it.max}
function save_prefs(){localStorage.setItem('jc_prefs',JSON.stringify({j:[...document.querySelectorAll('.jsel:checked')].map(x=>x.value),samp:$('#samp').value,exp:$('#exp').value,subject:$('#subject').value,allj:$('#allj').checked,sort:$('#sort').value,unscored:$('#unscored').checked,blind:blind(),grader:me()}))}
function filter(keepKey){save_prefs();const js=sel(),sp=$('#samp').value,e=$('#exp').value,s=$('#subject').value;
 list=all.filter(it=>(!sp||it.in.includes(sp))&&(!e||it.solver===e)&&(!s||it.subject===s)
  &&(blind()||!$('#allj').checked||js.every(j=>it.scores[j]!=null))&&(!$('#unscored').checked||it.human[me()]==null));
 if($('#sort').value==='dis'&&!blind())list.sort((a,b)=>spread(b,js)-spread(a,js));
 i=keepKey?Math.max(0,list.findIndex(x=>x.key===keepKey)):0;stats();show()}
// Mean |difference| (in % of max points) between columns over the list: each grader against every
// judge and grader, and the selected judges against each other (when at most 4 are selected).
function stats(){const js=sel(),gs=graders.filter(g=>(!blind()||g===me())&&list.some(it=>it.human[g]!=null)),out=[];
 const val=(it,c)=>c.startsWith('@')?it.human[c.slice(1)]:it.scores[c];
 const pair=(a,b)=>{const d=list.map(it=>[val(it,a),val(it,b),it.max]).filter(x=>x[0]!=null&&x[1]!=null);if(!d.length)return;
  const m=d.reduce((s,x)=>s+Math.abs(x[0]-x[1])/x[2],0)/d.length;out.push(`${a.replace('@','')} vs ${b.replace('@','')}: ${(100*m).toFixed(1)}% (n=${d.length})`)};
 const cols=[...gs.map(g=>'@'+g),...js];
 for(let a=0;a<cols.length;a++)for(let b=a+1;b<cols.length;b++)if(cols[a].startsWith('@')||js.length<=4)pair(cols[a],cols[b]);
 $('#stats').textContent=out.length?'mean |Δ| per question: '+out.join(' · '):''}
function judgeCard(name,v,mx){const info=judges.find(j=>j.name===name)||{};
 let h=`<div class="card"><div style="display:flex;justify-content:space-between;align-items:baseline;gap:8px"><div><span class="jname">${esc(name)}</span> <span class="jmodel">${esc(info.model||'')}</span></div>`;
 if(v.score==null)return h+`</div><span class="chip bad">grading failed</span><div class="txt sm">${esc(v.error)}</div></div>`;
 h+=`<div class="big">${fmt(v.score)} <span class="mute" style="font-size:14px;font-weight:400">/ ${fmt(mx)} (median)</span></div></div>`;
 h+=`<div class="mute sm">${v.stale_answer?'<span class="chip bad">answer changed since</span>':''}${fmt(v.latency_seconds)} s for ${v.samples.length} samples</div>`;
 h+=`<table class="t" style="margin-top:6px"><tr><th>sample</th><th class="n">pts</th><th>reasoning</th></tr>`+v.samples.map((s,n)=>
  `<tr><td>${n+1}</td><td class="n ${s.points===0?'lo':s.points===mx?'hi':''}">${fmt(s.points)}</td><td class="txt">${esc(s.reasoning)}</td></tr>`).join('')+'</table>';
 return h+'</div>'}
function gradesTable(d,js){const mx=d.question.max_points,gs=graders.filter(g=>g===me()||(!blind()&&d.human[g]));
 let h=`<div class="card"><h3>grades</h3><table class="t"><tr><th>who</th><th class="n">points / ${fmt(mx)}</th><th>samples / note</th></tr>`;
 for(const g of gs){const x=d.human[g];
  h+=`<tr><td class="g"><b>${esc(g)}</b></td><td class="n g">${g===me()?`<input class="pts" id="pts" type="number" min="0" max="${mx}" step="0.25" value="${x?x.points:''}">`:fmt(x&&x.points)}</td>
   <td class="g sm">${x?`<span class="mute">${esc(x.time)}</span>${x.response_sha256!==d.response_sha256?' <span class="chip bad">answer changed since</span>':''}${g!==me()&&x.note?`<div class="txt">${esc(x.note)}</div>`:''}`:''}</td></tr>`}
 const nums=js.map(j=>(d.judges[j]||{}).score).filter(x=>x!=null),dif=nums.length>1&&Math.max(...nums)!==Math.min(...nums);
 for(const j of js){const v=d.judges[j];h+=`<tr><td>${esc(j)}</td><td class="n ${dif?'lo':''}">${v?fmt(v.score):'–'}</td><td class="sm mute">${v&&v.samples?v.samples.map(s=>fmt(s.points)).join(' · '):v&&v.error?'failed':'not graded'}</td></tr>`}
 return h+'</table></div>'}
function renderLeft(){const d=cur,q=d.question,s=d.source,js=sel();
 let h=`<div class="card"><b>${esc(q.id)}</b> · ${esc(q.problem_title)}${q.label?' · question '+esc(q.label):''} · ${fmt(q.max_points)} pts<br>
  <span class="mute">solver <b>${esc(s.solver)}</b> · ${esc(s.key)}</span>
  ${s.finish_reason&&s.finish_reason!=='stop'?`<span class="chip warn">answer finish ${esc(s.finish_reason)}</span>`:''}
  ${d.response_split==='full'?'<span class="chip warn" title="the answer could not be split by question: the judge sees the answers to all questions of this problem">whole answer</span>':''}</div>`;
 h+=gradesTable(d,js);for(const j of js)if(d.judges[j])h+=judgeCard(j,d.judges[j],q.max_points);
 $('#left').innerHTML=h;$('#note').value=(d.human[me()]||{}).note||''}
function renderRight(){const d=cur,q=d.question;
 const ctx=q.context_questions.map(c=>`<div><b>Question ${esc(c.label)}</b><div class="txt">${esc(c.text)}</div></div>`).join('<hr>');
 let h=`<div class="card"><details ${q.preamble.length<1500?'open':''}><summary>preamble</summary><div class="txt">${esc(q.preamble||'(none)')}</div></details>
  ${ctx?`<details><summary>earlier questions (${q.context_questions.length})</summary>${ctx}</details>`:''}
  <h3 style="margin-top:8px">question ${esc(q.label)} (graded)</h3><div class="txt">${esc(q.text)}</div></div>
  <div class="card"><details><summary>reference solution</summary><div class="txt">${esc(q.reference_solution)}</div></details>
  <details><summary>rubric</summary><div class="txt">${esc(q.rubric)}</div></details></div>`;
 h+=`<div class="card"><h3>answer <button class="sm" id="raw">${rawMode?'show rendered':'show raw'}</button></h3>${rawMode?`<div class="txt nomath">${esc(d.response)}</div>`:md(d.response)}</div>`;
 $('#right').innerHTML=h;math($('#right'));$('#right').scrollTop=0;
 $('#raw').onclick=()=>{rawMode=!rawMode;localStorage.setItem('jc_raw',rawMode?'1':'0');renderRight()}}
async function show(){if(!list.length){$('#left').innerHTML='<p class="mute">Nothing matches these filters.</p>';$('#right').innerHTML='';$('#pos').textContent='0/0';cur=null;return}
 i=(i+list.length)%list.length;$('#pos').textContent=`${i+1}/${list.length}`;$('#saved').textContent='';
 cur=await J('/api/item?key='+encodeURIComponent(list[i].key));renderLeft();renderRight()}
async function saveHuman(clear){if(!cur)return;const p=$('#pts');
 if(!clear&&(!p||p.value==='')){alert('Enter the points first.');p&&p.focus();return}
 const res=await J('/api/human',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({key:cur.key,grader:me(),points:clear?null:p.value,note:$('#note').value,clear})});
 if(!res.ok){alert('Not saved: '+(res.error||'error'));return}
 cur=await J('/api/item?key='+encodeURIComponent(cur.key));const tot={};for(const [g,x] of Object.entries(cur.human))tot[g]=x.points;
 list[i].human=tot;all.find(x=>x.key===cur.key).human=tot;stats();renderLeft();$('#saved').textContent=clear?'cleared':'saved'}
$('#prev').onclick=()=>{i--;show()};$('#next').onclick=()=>{i++;show()};$('#save').onclick=()=>saveHuman(false);$('#clear').onclick=()=>saveHuman(true);
['#samp','#exp','#subject','#allj','#sort','#unscored','#blind','#grader'].forEach(s=>$(s).onchange=()=>filter(cur&&cur.key));
document.addEventListener('keydown',e=>{const t=e.target;
 if(t.tagName==='TEXTAREA'||(t.tagName==='INPUT'&&t.type!=='checkbox')){if(e.key==='Escape')t.blur();else if(e.key==='Enter'){e.preventDefault();saveHuman(false)}return}
 if(t.tagName==='SELECT')return;const k=e.key;if(e.metaKey||e.ctrlKey||e.altKey)return;
 if(k==='j'||k==='ArrowRight'){i++;show()}else if(k==='k'||k==='ArrowLeft'){i--;show()}else if(k==='s')saveHuman(false);
 else if(k==='u')saveHuman(true);else if(k==='n'){e.preventDefault();$('#note').focus()}else if(k==='p'){e.preventDefault();$('#pts')&&$('#pts').focus()}});
(async()=>{const d=await J('/api/list');all=d.items;judges=d.judges;graders=d.graders;let pr={};try{pr=JSON.parse(localStorage.getItem('jc_prefs')||'{}')}catch(e){}
 const want=new Set(pr.j&&pr.j.length?pr.j:judges.map(j=>j.name));
 $('#jpick').innerHTML=judges.length?'judges: '+judges.map(j=>`<label title="${esc(j.model)} · ${j.graded} graded${j.errors?', '+j.errors+' failed':''}"><input type="checkbox" class="jsel" value="${esc(j.name)}" ${want.has(j.name)?'checked':''}> ${esc(j.name)} <span class="mute sm">(${j.graded})</span></label>`).join(''):'<span class="mute">no judge results yet (calibration/run_judges.py)</span>';
 d.samples.forEach(s=>$('#samp').insertAdjacentHTML('beforeend',`<option>${esc(s)}</option>`));
 graders.forEach(g=>$('#grader').insertAdjacentHTML('beforeend',`<option>${esc(g)}</option>`));
 [...new Set(all.map(x=>x.solver))].sort().forEach(s=>$('#exp').insertAdjacentHTML('beforeend',`<option>${esc(s)}</option>`));
 [...new Set(all.map(x=>x.subject))].sort().forEach(s=>$('#subject').insertAdjacentHTML('beforeend',`<option>${esc(s)}</option>`));
 $('#samp').value=pr.samp??(d.samples.includes('review_me')?'review_me':'');$('#exp').value=pr.exp||'';$('#subject').value=pr.subject||'';if(pr.allj!=null)$('#allj').checked=pr.allj;
 if(pr.sort)$('#sort').value=pr.sort;$('#unscored').checked=!!pr.unscored;$('#blind').checked=pr.blind??true;$('#grader').value=graders.includes(pr.grader)?pr.grader:'me';
 document.querySelectorAll('.jsel').forEach(x=>x.onchange=()=>filter(cur&&cur.key));
 all.sort((a,b)=>a.id.localeCompare(b.id,undefined,{numeric:true})||a.solver.localeCompare(b.solver));
 window.addEventListener('load',()=>{if(cur)renderRight()});filter()})();
</script></body></html>"""


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--port", type=int, default=8766)
    args = p.parse_args(argv)
    Handler.items = {it["item_id"]: it for it in load_jsonl(HERE / "items.jsonl")}
    Handler.results, Handler.judges = load_results(Handler.items)
    Handler.human = load_human()
    Handler.samples = load_samples()
    print(f"{len(Handler.items)} questions; judges: "
          + (", ".join(f"{j['name']} ({j['graded']} graded, {j['errors']} failed)" for j in Handler.judges) or "none yet"))
    print("samples: " + (", ".join(f"{s} ({len(k)})" for s, k in Handler.samples.items()) or "none"))
    print(f"{sum(len(h) for h in Handler.human.values())} manual grades ({HUMAN.relative_to(HERE.parent)})")
    print(f"open http://127.0.0.1:{args.port}   (Ctrl+C to stop)")
    ThreadingHTTPServer(("127.0.0.1", args.port), Handler).serve_forever()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
