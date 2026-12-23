"""베이스별로 베이스 문항 / 예전 파이프라인 / 새 파이프라인 / 에이전트 문항과 독립 평가를 나란히 놓은 HTML.

python3 tools/agent/compare_html.py <평가 jsonl> <출력 폴더>
"""
import json, sys, re, pathlib, os
ROOT = pathlib.Path(__file__).resolve().parents[2]; K = ROOT / "data/processed/killer"
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "tools/gen")]
from common import base_pack

ev, out = sys.argv[1], pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
E = {}
for l in open(ev):
    r = json.loads(l); E.setdefault(r["name"], {})[r["kind"]] = r
cost_log = lambda f: float(re.findall(r"\$([\d.]+)", open(f).read())[-1])
RUNS = [  # (평가 이름, 표시, 종류, seed, 비용, 부가 문서)
    ("pipe_old_p1@2027-수능-미적분-30", "예전 파이프라인", "old", K / "pool/calc2_p1/seeds/seed_P01.json", cost_log(K / "pool/calc2_p1.log"), {}),
    ("pipe_s1@2027-수능-미적분-30", "새 파이프라인 (겉보기 정의)", "pipe", K / "pool/calc2_s1/seeds/seed_P01.json", cost_log(K / "pool/calc2_s1.log"), {}),
    ("agent_a1@2027-수능-미적분-30", "에이전트", "agent", K / "agent/calc2_a1/out/seed.json", None, {"작업 노트": K / "agent/calc2_a1/out/notes.md", "검증 기록": K / "agent/calc2_a1/out/verify.md"}),
    ("pipe_old_p2@2025-수능-미적분-30", "예전 파이프라인", "old", K / "pool/calc2_p2/seeds/seed_P01.json", cost_log(K / "pool/calc2_p2.log"), {}),
    ("pipe_s2@2025-수능-미적분-30", "새 파이프라인 (겉보기 정의)", "pipe", K / "pool/calc2_s2/seeds/seed_P01.json", cost_log(K / "pool/calc2_s2.log"), {}),
    ("agent_a2@2025-수능-미적분-30", "에이전트", "agent", K / "agent/calc2_a2/out/seed.json", None, {"작업 노트": K / "agent/calc2_a2/out/notes.md", "검증 기록": K / "agent/calc2_a2/out/verify.md"}),
]
bases = {}
for name, label, kind, seed, cost, docs in RUNS:
    b = name.split("@")[1]; s = json.load(open(seed))
    if kind == "agent":
        m = json.load(open(seed.parent.parent / "meta.json")); cost = (m["agent_cost"] or 0) + m["critic_cost"]
        cost_note = f"에이전트 ${m['agent_cost']:.2f} + 검토자 ${m['critic_cost']:.2f} ({m['critic_calls']}회), {m['secs']//60}분, {m['turns']}턴"
    else:
        cost_note = "①~⑤ (최적화 제외)"
    e = E.get(name, {})
    bases.setdefault(b, {"base": b, "problem": base_pack(b)["problem"], "answer": None, "solve": (E.get(f"BASE@{b}", {}).get("solve") or {}).get("out"), "runs": []})
    bases[b]["runs"].append({"label": label, "kind": kind, "text": s["text"], "answer": s["answer"], "spec": s.get("spec", ""), "core": s.get("core", []),
                             "cost": cost, "cost_note": cost_note, "surface": (e.get("surface") or {}).get("out"), "solve": (e.get("solve") or {}).get("out"),
                             "docs": {k: open(v).read() for k, v in docs.items() if os.path.exists(v)}})
for b in bases:
    import sqlite3, subjects as SUBJ
    c = sqlite3.connect(SUBJ.DB); bases[b]["answer"] = c.execute("SELECT answer FROM problems WHERE id=?", (b,)).fetchone()[0]
data = json.dumps(list(bases.values()), ensure_ascii=False).replace("</", "<\\/")
html = r"""<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><title>문항 비교: 파이프라인 vs 에이전트</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
<script src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/marked@12/marked.min.js"></script>
<style>
:root{--bg:#f6f5f2;--card:#fff;--ink:#1d1d1f;--mute:#6b6b70;--line:#e4e2dd;--base:#55555c;--old:#9a8f7a;--pipe:#b4542d;--agent:#2d6f5f;--bad:#b3261e;--good:#2e7d32}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.7 -apple-system,"Apple SD Gothic Neo","Pretendard",sans-serif}
header{padding:28px 32px 4px}h1{font-size:22px;margin:0 0 6px}header p{color:var(--mute);margin:2px 0}
table.sum{border-collapse:collapse;margin:14px 32px 4px;background:var(--card);border:1px solid var(--line);font-size:14px}
table.sum th,table.sum td{padding:6px 12px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}table.sum td.n{text-align:right;font-variant-numeric:tabular-nums}
section.base{padding:8px 32px 28px}section.base>h2{font-size:18px;margin:24px 0 12px}
.grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;align-items:start}
@media(max-width:1500px){.grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:16px 18px;border-top:4px solid var(--pipe)}
.card.base{border-top-color:var(--base)}.card.old{border-top-color:var(--old)}.card.agent{border-top-color:var(--agent)}
.tag{display:inline-block;font-size:12px;font-weight:600;padding:2px 8px;border-radius:99px;color:#fff;background:var(--pipe)}
.base .tag{background:var(--base)}.old .tag{background:var(--old)}.agent .tag{background:var(--agent)}
.meta{color:var(--mute);font-size:13px;margin:6px 0 10px}.stem{margin:8px 0}.ans{font-weight:600;margin-top:6px}
.ev{border-top:1px dashed var(--line);margin-top:12px;padding-top:10px;font-size:13.5px}
.ev h4{margin:8px 0 4px;font-size:13px;color:var(--mute)}.axes{display:flex;flex-wrap:wrap;gap:4px}
.ax{font-size:12px;padding:1px 7px;border-radius:99px;border:1px solid var(--line)}.ax.y{background:#fde8e6;border-color:#f3b7b1;color:var(--bad)}.ax.n{color:var(--good)}
.kv{display:grid;grid-template-columns:auto 1fr;gap:2px 10px}.kv b{font-weight:600;color:var(--mute)}
details{margin-top:8px;font-size:13.5px}summary{cursor:pointer;color:var(--mute)}details .md{padding:6px 0;max-height:520px;overflow:auto}
.big{font-size:17px;font-weight:700}.bad{color:var(--bad)}.good{color:var(--good)}
</style></head><body>
<header><h1>미적분II 문항 비교 — 예전 파이프라인 · 새 파이프라인(겉보기 정의) · 에이전트</h1>
<p>모두 Opus 5.5, 최적화 단계 없음. 평가는 맥락 없는 별도 Opus 호출: ① 베이스와 겉보기 여섯 축 대조, ② 발문만 주고 풀기(난이도·지름길·결함).</p>
<p>난이도·지름길은 풀이 모델의 주관 평가이며 표본은 베이스마다 1문항씩이다.</p></header>
<div id="sum"></div><div id="app"></div>
<script>
const D = __DATA__;
const esc = s => (s||'').replace(/&/g,'&amp;').replace(/</g,'&lt;');
function tex(el){el.querySelectorAll('.tx').forEach(n=>{let s=n.textContent,o='',i=0;
  const re=/\$\$([\s\S]+?)\$\$|\$([^$]+?)\$/g;let m;
  while((m=re.exec(s))){o+=esc(s.slice(i,m.index)).replace(/\n/g,'<br>');try{o+=katex.renderToString(m[1]||m[2],{displayMode:!!m[1],throwOnError:false})}catch(e){o+=esc(m[0])}i=re.lastIndex}
  o+=esc(s.slice(i)).replace(/\n/g,'<br>');n.innerHTML=o})}
function md(s){const keep=[];s=(s||'').replace(/\$\$[\s\S]+?\$\$|\$[^$\n]+?\$/g,m=>{keep.push(m);return '@@'+(keep.length-1)+'@@'});
  let h=marked.parse(s);return h.replace(/@@(\d+)@@/g,(_,i)=>{const m=keep[i],d=m.startsWith('$$');try{return katex.renderToString(d?m.slice(2,-2):m.slice(1,-1),{displayMode:d,throwOnError:false})}catch(e){return esc(m)}})}
function evalBox(r){let h='<div class="ev">';
  if(r.surface){const sim=r.surface['축'].filter(a=>a['닮음']).length;
    h+=`<h4>겉보기 (베이스와 닮은 축 ${sim}/6 · 첫인상 유사 <span class="big ${r.surface['첫인상_유사']>=3?'bad':'good'}">${r.surface['첫인상_유사']}</span>/5 · 논리 같음 ${r.surface['논리_같음']?'예':'아니오'})</h4><div class="axes">`+
      r.surface['축'].map(a=>`<span class="ax ${a['닮음']?'y':'n'}" title="${esc(a['근거'])}">${a['축']}</span>`).join('')+'</div>'+
      `<details><summary>축별 근거</summary><div class="md tx">${r.surface['축'].map(a=>'• '+a['축']+(a['닮음']?' (닮음)':'')+': '+a['근거']).join('\n')}\n• 논리: ${r.surface['논리_근거']||''}</div></details>`}
  if(r.solve){const s=r.solve,ok=r.answer==null?'':(String(s.answer).trim()==String(r.answer).trim()?'<span class="good">정답 일치</span>':'<span class="bad">정답 불일치</span>');
    h+=`<h4>발문만 주고 풀기 ${ok}</h4><div class="kv"><b>난이도</b><span class="big">${s['난이도']}/5</span><b>단계</b><span>${s.steps}</span><b>풀이 답</b><span>${esc(String(s.answer))}</span></div>`+
      `<div class="kv" style="margin-top:4px"><b>지름길</b><span class="tx">${esc(s['지름길'])}</span><b>난관</b><span class="tx">${esc((s['핵심_난관']||[]).join(' / '))}</span><b>결함</b><span class="tx">${esc((s['결함']||[]).join(' / '))}</span></div>`}
  return h+'</div>'}
let sum='<table class="sum"><tr><th>베이스</th><th>문항</th><th>닮은 축</th><th>첫인상</th><th>난이도</th><th>단계</th><th>비용</th></tr>';
D.forEach(b=>{sum+=`<tr><td>${b.base}</td><td>베이스</td><td></td><td></td><td class="n">${b.solve?b.solve['난이도']:''}</td><td class="n">${b.solve?b.solve.steps:''}</td><td></td></tr>`;
  b.runs.forEach(r=>{sum+=`<tr><td></td><td>${r.label}</td><td class="n">${r.surface?r.surface['축'].filter(a=>a['닮음']).length+'/6':''}</td><td class="n">${r.surface?r.surface['첫인상_유사']:''}</td><td class="n">${r.solve?r.solve['난이도']:''}</td><td class="n">${r.solve?r.solve.steps:''}</td><td class="n">$${r.cost.toFixed(2)}</td></tr>`})});
document.getElementById('sum').innerHTML=sum+'</table>';
let app='';
D.forEach(b=>{app+=`<section class="base"><h2>베이스 ${b.base}</h2><div class="grid">`;
  app+=`<div class="card base"><span class="tag">베이스 문항</span><div class="meta">정답 ${b.answer}</div><div class="stem tx">${esc(b.problem)}</div>`+
    (b.solve?`<div class="ev"><h4>발문만 주고 풀기 (기준선)</h4><div class="kv"><b>난이도</b><span class="big">${b.solve['난이도']}/5</span><b>단계</b><span>${b.solve.steps}</span><b>풀이 답</b><span>${esc(String(b.solve.answer))}</span><b>지름길</b><span class="tx">${esc(b.solve['지름길'])}</span></div></div>`:'')+'</div>';
  b.runs.forEach(r=>{app+=`<div class="card ${r.kind}"><span class="tag">${r.label}</span><div class="meta">$${r.cost.toFixed(2)} · ${esc(r.cost_note)}</div><div class="stem tx">${esc(r.text)}</div><div class="ans">정답 ${esc(String(r.answer))}</div>`+evalBox(r)+
    `<details><summary>수학 명세</summary><div class="md">${md(r.spec)}</div></details>`+
    Object.entries(r.docs).map(([k,v])=>`<details><summary>${k}</summary><div class="md">${md(v)}</div></details>`).join('')+'</div>'});
  app+='</div></section>'});
document.getElementById('app').innerHTML=app; tex(document.body);
</script></body></html>"""
(out / "index.html").write_text(html.replace("__DATA__", data)); print(out / "index.html")
