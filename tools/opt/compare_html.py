"""실행 여러 개의 최종 문항을 베이스별로 나란히 놓은 HTML을 만든다.

python3 tools/opt/compare_html.py <비교 폴더>
비교 폴더 아래 각 실행 폴더(<run>/opt/once.json, <run>/pool.log, <run>/opt.log)를 읽는다.
"""
import json, re, sys, pathlib

C = pathlib.Path(sys.argv[1])
MODEL = {"p1": "Opus 5.5", "p2": "Opus 5.5", "p1ds": "DeepSeek V4.1 Flash", "p2ds": "DeepSeek V4.1 Flash"}

runs = []
for d in sorted(p for p in C.iterdir() if (p / "opt/once.json").exists()):
    o = json.load(open(d / "opt/once.json"))[0]
    a, b = o["after"], o["before"]
    meta = json.load(open(d / "pool/meta.json")) if (d / "pool/meta.json").exists() else {}
    cost = lambda f: float(re.findall(r"\$([\d.]+)", (d / f).read_text())[-1])
    base = (meta.get("bases") or [""])[0] if isinstance(meta.get("bases"), list) else ""
    if not base:
        m = re.search(r"(\d{4}-[^']+?-\d+)#D", (d / "pool.log").read_text()); base = m.group(1) if m else "?"
    runs.append({"run": d.name, "model": MODEL.get(d.name, d.name), "base": base,
                 "draft": cost("pool.log"), "opt": cost("opt.log"),
                 "text": a["text"], "answer": a["answer"], "before": b["text"], "before_answer": b["answer"],
                 "core": a["core"], "spec": a["spec"], "trace": a.get("trace", []),
                 "log": [{"group": l["group"], "flags": l["flags"], "why": l.get("난이도영향", "")} for l in a.get("log", [])]})

data = json.dumps(runs, ensure_ascii=False).replace("</", "<\\/")
html = r"""<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><title>문항 비교: Opus vs DeepSeek</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
<script src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/marked@12/marked.min.js"></script>
<style>
:root{--bg:#f6f5f2;--card:#fff;--ink:#1d1d1f;--mute:#6b6b70;--line:#e4e2dd;--opus:#b4542d;--ds:#2d5fb4}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.7 -apple-system,"Apple SD Gothic Neo","Pretendard",sans-serif}
header{padding:28px 32px 8px}h1{font-size:22px;margin:0 0 4px}header p{color:var(--mute);margin:0}
table.sum{border-collapse:collapse;margin:16px 32px;background:var(--card);border:1px solid var(--line);font-size:14px}
table.sum th,table.sum td{padding:6px 12px;border-bottom:1px solid var(--line);text-align:left}table.sum td.n{text-align:right;font-variant-numeric:tabular-nums}
section.base{padding:8px 32px 24px}section.base>h2{font-size:17px;margin:20px 0 10px;color:var(--mute)}
.row{display:grid;grid-template-columns:1fr 1fr;gap:18px;align-items:start}
.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:20px 22px;border-top:4px solid var(--opus)}
.card.ds{border-top-color:var(--ds)}
.tag{display:inline-block;font-size:12px;font-weight:600;padding:2px 8px;border-radius:99px;color:#fff;background:var(--opus)}.ds .tag{background:var(--ds)}
.meta{color:var(--mute);font-size:13px;margin:6px 0 14px}
.prob{font-size:16px;line-height:1.95}.prob .katex-display{margin:.6em 0}
.ans{margin-top:12px;padding:8px 12px;background:#f3f1ec;border-radius:6px;font-weight:600}
.trace{display:flex;gap:6px;flex-wrap:wrap;margin:12px 0 0}.trace span{font-size:12px;padding:2px 8px;border-radius:4px;background:#eee}
.trace .pass{background:#e2f1e4;color:#22662e}.trace .fix{background:#fbeedd;color:#8a5212}
details{margin-top:12px;border-top:1px dashed var(--line);padding-top:8px}summary{cursor:pointer;color:var(--mute);font-size:13px}
details .md{font-size:14px}details .md h2{font-size:15px;margin:14px 0 4px}
.core li{margin-bottom:6px}
.toolbar{padding:0 32px;color:var(--mute);font-size:13px}.toolbar label{margin-right:14px;cursor:pointer}
</style></head><body>
<header><h1>미적분II 한 문제 생성 — Opus vs DeepSeek</h1>
<p>설정: ①은 전체, ②부터 파생 대상 1개 → 닫힌 최적화 1회. 정답·풀이는 모델이 낸 것이며 검증하지 않았다.</p></header>
<div class="toolbar"><label><input type="checkbox" id="openAll"> 핵심 장치·명세 모두 펼치기</label><label><input type="checkbox" id="showBefore"> 최적화 전 문항도 보기</label></div>
<table class="sum" id="sum"></table>
<div id="bases"></div>
<script type="application/json" id="data">__DATA__</script>
<script>
const R = JSON.parse(document.getElementById('data').textContent);
// 수식을 먼저 떼어 둔 뒤 markdown을 렌더링하고 KaTeX로 되돌린다
function render(src, md=true){
  const math=[]; let s=src.replace(/\$\$([\s\S]+?)\$\$|\\\[([\s\S]+?)\\\]|\$([^\$\n]+?)\$/g,(m,a,b,c)=>{math.push({t:a??b??c,d:!!(a??b)});return `@@M${math.length-1}@@`;});
  let h = md ? marked.parse(s,{breaks:true}) : s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/\n/g,'<br>');
  return h.replace(/@@M(\d+)@@/g,(m,i)=>{const x=math[i];try{return katex.renderToString(x.t,{displayMode:x.d,throwOnError:false})}catch(e){return x.t}});
}
const isDS = r => /DeepSeek/.test(r.model), money = v => '$'+v.toFixed(2);
document.getElementById('sum').innerHTML = '<tr><th>실행</th><th>모델</th><th>베이스</th><th>드래프트</th><th>최적화</th><th>합계</th><th>정답</th><th>최적화에서 걸린 항목</th></tr>' +
  R.map(r=>`<tr><td>${r.run}</td><td>${r.model}</td><td>${r.base}</td><td class=n>${money(r.draft)}</td><td class=n>${money(r.opt)}</td><td class=n><b>${money(r.draft+r.opt)}</b></td><td class=n>${r.answer}</td><td>${r.trace.reduce((s,t)=>s+t.flags,0)}</td></tr>`).join('');
const bases = [...new Set(R.map(r=>r.base))];
document.getElementById('bases').innerHTML = bases.map(b=>{
  const rs = R.filter(r=>r.base===b).sort((x,y)=>isDS(x)-isDS(y));
  return `<section class=base><h2>베이스 ${b}</h2><div class=row>${rs.map(r=>`
  <div class="card ${isDS(r)?'ds':''}">
    <span class=tag>${r.model}</span> <b>${r.run}</b>
    <div class=meta>비용 ${money(r.draft+r.opt)} (드래프트 ${money(r.draft)} + 최적화 ${money(r.opt)})</div>
    <div class=prob>${render(r.text,false)}</div>
    <div class=ans>정답 ${r.answer}</div>
    <div class=trace>${r.trace.map(t=>`<span class="${t.result==='통과'?'pass':'fix'}">${t.group} ${t.result}${t.flags?' · '+t.flags:''}</span>`).join('')}</div>
    <details class=before><summary>최적화 전 문항 (정답 ${r.before_answer})</summary><div class=prob>${render(r.before,false)}</div></details>
    <details class=x><summary>핵심 장치</summary><ul class=core>${r.core.map(c=>`<li>${render(c,false)}</li>`).join('')}</ul></details>
    <details class=x><summary>최적화 판정 기록</summary><div class=md>${r.log.map(l=>`<p><b>${l.group}</b> ${l.flags.map(f=>f.join(' ')).join(', ')}<br>${render(l.why,false)}</p>`).join('')}</div></details>
    <details class=x><summary>명세 전체</summary><div class=md>${render(r.spec)}</div></details>
  </div>`).join('')}</div></section>`;}).join('');
document.getElementById('openAll').onchange=e=>document.querySelectorAll('details.x').forEach(d=>d.open=e.target.checked);
document.getElementById('showBefore').onchange=e=>document.querySelectorAll('details.before').forEach(d=>d.open=e.target.checked);
</script></body></html>
"""
(C / "index.html").write_text(html.replace("__DATA__", data))
print(C / "index.html")
