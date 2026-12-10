"""관계형 DB(calc1_killer.sqlite)를 읽어 문항 관계 그래프 HTML을 만든다.

- 점 = 문항. 엣지 = 두 문항의 항목 사이에 논리 유사 판정이 있음 (파생 대상 기준 / 숨은 조건 기준 선택)
- 점 클릭: 그 문항의 스키마와, 연결된 문항별 근거(어떤 항목끼리 왜 유사한지)
- 엣지 클릭: 그 두 문항을 잇는 항목 쌍 근거

사용: python3 tools/db/build_db.py && python3 tools/render/build_db_graph.py
출력: data/processed/killer/schema_v03/db_graph.html
"""
import json, sqlite3, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
SD = ROOT / "data/processed/killer/schema_v03"


def main():
    con = sqlite3.connect(SD / "calc1_killer.sqlite"); con.row_factory = sqlite3.Row
    P = []
    for r in con.execute("SELECT * FROM problems ORDER BY year, exam, number"):
        rec = json.loads(r["raw_json"])
        rec["_p"] = {k: r[k] for k in ("year", "exam", "subject", "number", "score", "answer", "problem", "figure_description")}
        rec["_p"]["choices"] = json.loads(r["choices"]) if r["choices"] else []
        rec["_img"] = r["img"]
        P.append(rec)
    I = {r["key"]: {"p": r["problem_id"], "id": r["local_id"], "k": r["kind"], "lb": r["라벨"] or "", "o": r["원문"] or "",
                    "i": r["해석된꼴"] or "", "sm": r["요약"] or "", "pr": json.loads(r["성질"]) if r["성질"] else []}
         for r in con.execute("SELECT * FROM items WHERE kind IN ('파생 대상','숨은 조건')")}
    S = [{"k": r["kind"], "x": r["x"], "y": r["y"], "c": r["확신"], "cr": r["교차적합"], "sh": r["공유_논리"] or "",
          "d": r["차이"] or "", "r": r["근거"] or ""}
         for r in con.execute("SELECT * FROM similarity WHERE 유사=1")]
    data = json.dumps({"P": P, "I": I, "S": S}, ensure_ascii=False).replace("</", "<\\/")
    out = SD / "db_graph.html"
    out.write_text(TEMPLATE.replace("__DATA__", data), encoding="utf-8")
    print("wrote", out, len(P), "problems", len(S), "similar item pairs")


TEMPLATE = r"""<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>미적분I 킬러 문항 관계 DB</title>
<link rel="stylesheet" href="assets/katex/katex.min.css"><script src="assets/katex/katex.min.js"></script><script src="assets/katex/auto-render.min.js"></script>
<style>
:root{--bg:#f6f7f9;--card:#fff;--ink:#1d2330;--mute:#6b7280;--line:#e5e7eb;--acc:#2f5bd3;--hid:#b45309;--dir:#047857;--der:#7c3aed;--unk:#2563eb}
*{box-sizing:border-box}body{margin:0;font-family:-apple-system,"Apple SD Gothic Neo","Noto Sans KR",sans-serif;color:var(--ink);background:var(--bg);font-size:14px;line-height:1.55;height:100vh;display:flex;flex-direction:column}
#top{display:flex;gap:14px;align-items:center;padding:8px 14px;background:#fff;border-bottom:1px solid var(--line);flex-wrap:wrap}
#top h1{font-size:16px;margin:0 6px 0 0}
.seg{display:inline-flex;border:1px solid #cbd5e1;border-radius:8px;overflow:hidden}
.seg button{border:none;background:#fff;padding:5px 12px;font:inherit;cursor:pointer}
.seg button.on{background:#1d2330;color:#fff}
#top label{font-size:12px;color:#374151}#top select,#top input[type=text]{font:inherit;padding:3px 6px;border:1px solid #d1d5db;border-radius:6px}
#stat{font-size:12px;color:var(--mute)}
#body{flex:1;display:grid;grid-template-columns:1fr 600px;min-height:0}
#gwrap{position:relative;min-width:0;background:#fbfcfd}
svg{width:100%;height:100%;cursor:grab;display:block}
.edge{stroke:#94a3b8;stroke-opacity:.45;cursor:pointer}.edge:hover{stroke:#1d2330;stroke-opacity:.9}
.edge.hl{stroke:#2563eb;stroke-opacity:.9}.edge.dim{stroke-opacity:.06}
.node circle{stroke:#fff;stroke-width:1.5;cursor:pointer}.node text{font-size:10px;fill:#374151;pointer-events:none;paint-order:stroke;stroke:#fbfcfd;stroke-width:3px}
.node.sel circle{stroke:#111;stroke-width:3}.node.dim{opacity:.18}
#legend{position:absolute;left:10px;bottom:10px;background:#fffffff0;border:1px solid var(--line);border-radius:8px;padding:6px 10px;font-size:12px;max-width:60%}
#legend span{display:inline-flex;align-items:center;margin-right:10px;white-space:nowrap}#legend i{display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:4px}
#tip{position:absolute;pointer-events:none;background:#1d2330;color:#fff;font-size:12px;padding:4px 8px;border-radius:6px;display:none;max-width:360px}
#panel{overflow:auto;border-left:1px solid var(--line);background:var(--bg);padding:16px 20px 60px}
h2{font-size:15px;margin:20px 0 8px;padding-bottom:4px;border-bottom:2px solid var(--line)}h1.t{font-size:19px;margin:0}
.meta{color:var(--mute);margin-bottom:8px}
.badges span{display:inline-block;margin:0 6px 6px 0;padding:2px 8px;border-radius:999px;background:#eef2ff;color:#3730a3;font-size:12px}
.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:10px 12px;margin:8px 0}
.card .hd{display:flex;gap:8px;align-items:center;margin-bottom:4px;flex-wrap:wrap}
.tag{font-size:11px;font-weight:700;padding:1px 7px;border-radius:5px;color:#fff}
.t-U{background:var(--unk)}.t-M{background:#64748b}.t-D{background:var(--der)}.t-H{background:var(--hid)}.t-C{background:var(--dir)}.t-B{background:#0f766e}
.lbl{display:inline-block;min-width:64px;color:var(--mute);font-size:12px;vertical-align:top}.row{margin:2px 0}
.chain{display:flex;flex-wrap:wrap;align-items:center;gap:4px;margin-top:3px}.chain .s{background:#fafafa;border:1px solid var(--line);border-radius:6px;padding:2px 6px}.chain .a{color:var(--mute)}
.prob{white-space:pre-wrap}.ref{font-family:ui-monospace,monospace;font-size:12px;background:#f1f5f9;padding:0 5px;border-radius:4px;margin-right:3px}
.branch{border-left:3px solid #0f766e;padding-left:10px;margin:8px 0}.leaf{margin:4px 0;padding:5px 8px;border-radius:6px;border:1px solid var(--line);background:#fff}
.leaf.ex{background:#fef2f2;border-color:#fecaca}.leaf.keep{background:#ecfdf5;border-color:#a7f3d0}.leaf.ex .ln{color:#7f1d1d;opacity:.75}.exl{font-size:13px;margin-top:3px;color:#7f1d1d}
.note{background:#fffbeb;border:1px solid #fde68a;border-radius:8px;padding:8px 12px}
img.orig{max-width:100%;border:1px solid var(--line);border-radius:6px;background:#fff}details summary{cursor:pointer;color:var(--acc)}
table.kv td{padding:2px 10px 2px 0;vertical-align:top}table.kv td:first-child{color:var(--mute);white-space:nowrap}
.sims{margin-top:6px;padding-top:6px;border-top:1px dashed var(--line);font-size:13px}
.sims a,.go{color:var(--acc);cursor:pointer;font-weight:600;text-decoration:none}
.conf{font-size:11px;border-radius:5px;padding:0 5px;color:#fff;margin-left:3px}.c-높음{background:#059669}.c-중간{background:#d97706}.c-낮음{background:#9ca3af}
.cr{font-size:11px;color:#374151;background:#f3f4f6;border-radius:5px;padding:0 5px;margin-left:3px}
.nbr{background:#fff;border:1px solid var(--line);border-radius:10px;margin:8px 0;padding:8px 12px}
.ev{margin:6px 0 2px;padding:6px 8px;background:#f8fafc;border-radius:6px;font-size:13px}
.ev .pair{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:4px}.ev .pair div{background:#fff;border:1px solid var(--line);border-radius:6px;padding:4px 6px}
.lbx{font-weight:600}
.empty{color:var(--mute);padding:30px 10px}
</style></head><body>
<div id="top"><h1>미적분I 킬러 문항 관계 DB</h1>
 <span class="seg" id="mode"><button data-m="파생 대상">소재 연결 (파생 대상)</button><button data-m="숨은 조건">숨은 조건 연결</button></span>
 <label>확신 ≥ <select id="conf"><option value="0">낮음</option><option value="1" selected>중간</option><option value="2">높음</option></select></label>
 <label><input type="checkbox" id="cross"> 교차 적합 양방향만</label>
 <label>엣지 최소 근거 수 <select id="minw"><option>1</option><option>2</option><option>3</option></select></label>
 <label>색 <select id="color"><option value="유형">유형</option><option value="year">연도</option><option value="number">번호</option></select></label>
 <input type="text" id="q" placeholder="문항 검색 (예: 2024-수능)" size="18">
 <span id="stat"></span></div>
<div id="body"><div id="gwrap"><svg id="svg"><g id="vp"><g id="E"></g><g id="N"></g></g></svg><div id="legend"></div><div id="tip"></div></div>
<div id="panel"><div class="empty">점(문항)을 누르면 스키마와 연결 근거가, 선(엣지)을 누르면 두 문항을 잇는 항목 쌍이 여기에 나옵니다.<br><br>
상단에서 엣지 기준을 <b>소재(파생 대상)</b> 또는 <b>숨은 조건</b>으로 바꿀 수 있습니다. 선의 굵기는 두 문항 사이의 유사 항목 쌍 수입니다.</div></div></div>
<script>
const D=__DATA__;const $=id=>document.getElementById(id);
const esc=s=>String(s??'').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');const T=esc;
const CR={'낮음':0,'중간':1,'높음':2};const PI=Object.fromEntries(D.P.map(r=>[r.id,r]));
let mode='파생 대상',sel=null,edges=[],adj={};
const short=r=>`${String(r._p.year).slice(2)}·${r._p.exam==='수능'?'수능':r._p.exam.replace('월','')}·${r._p.number}`;
// ---------- 색 ----------
const PAL=['#2563eb','#dc2626','#059669','#d97706','#7c3aed','#0891b2','#db2777','#65a30d','#475569','#ea580c','#0d9488'];
function colorOf(r){const k=$('color').value;const v=k==='유형'?r['유형']:r._p[k];const vals=[...new Set(D.P.map(p=>k==='유형'?p['유형']:p._p[k]))].sort((a,b)=>String(a).localeCompare(String(b),'ko',{numeric:true}));
 if(k==='year'){const t=(r._p.year-2017)/10;return `hsl(${220-200*t},70%,48%)`}return PAL[vals.indexOf(v)%PAL.length]}
function legend(){const k=$('color').value;const vals=[...new Set(D.P.map(p=>k==='유형'?p['유형']:p._p[k]))].sort((a,b)=>String(a).localeCompare(String(b),'ko',{numeric:true}));
 $('legend').innerHTML=vals.map(v=>{const r=D.P.find(p=>(k==='유형'?p['유형']:p._p[k])===v);return `<span><i style="background:${colorOf(r)}"></i>${esc(v)}</span>`}).join('')}
// ---------- 엣지 집계 ----------
function okS(s){return s.k===mode&&CR[s.c]>=+$('conf').value&&(!$('cross').checked||s.cr==='양방향')}
function build(){
 const m={};D.S.filter(okS).forEach(s=>{const a=D.I[s.x].p,b=D.I[s.y].p;const [u,v]=a<b?[a,b]:[b,a];(m[u+'|'+v]=m[u+'|'+v]||{a:u,b:v,ev:[]}).ev.push(s)});
 edges=Object.values(m).filter(e=>e.ev.length>=+$('minw').value);adj={};
 edges.forEach(e=>{(adj[e.a]=adj[e.a]||[]).push(e);(adj[e.b]=adj[e.b]||[]).push(e)});
 const conn=Object.keys(adj).length;$('stat').textContent=`문항 ${D.P.length} · 연결된 문항 ${conn} · 엣지 ${edges.length} · 근거 항목 쌍 ${edges.reduce((a,e)=>a+e.ev.length,0)}`;
}
// ---------- 레이아웃 (간단한 force) ----------
const W=()=>$('gwrap').clientWidth,H=()=>$('gwrap').clientHeight;
const pos={};D.P.forEach((r,i)=>{const t=i/D.P.length*2*Math.PI;pos[r.id]={x:Math.cos(t)*300,y:Math.sin(t)*300,vx:0,vy:0}});
function layout(iter=500){
 const ids=D.P.map(r=>r.id);
 for(let it=0;it<iter;it++){const a=1-it/iter;
  for(let i=0;i<ids.length;i++){const p=pos[ids[i]];for(let j=i+1;j<ids.length;j++){const q=pos[ids[j]];let dx=p.x-q.x,dy=p.y-q.y,d2=dx*dx+dy*dy+.01;const f=2400/d2;const d=Math.sqrt(d2);dx/=d;dy/=d;p.vx+=dx*f;p.vy+=dy*f;q.vx-=dx*f;q.vy-=dy*f}}
  edges.forEach(e=>{const p=pos[e.a],q=pos[e.b];const dx=q.x-p.x,dy=q.y-p.y,d=Math.sqrt(dx*dx+dy*dy)+.01;const L=110/Math.sqrt(e.ev.length);const f=(d-L)*.02*Math.min(e.ev.length,4);p.vx+=dx/d*f;p.vy+=dy/d*f;q.vx-=dx/d*f;q.vy-=dy/d*f});
  ids.forEach(id=>{const p=pos[id];const g=adj[id]?.012:.03;p.vx-=p.x*g;p.vy-=p.y*g;const s=Math.min(1,Math.hypot(p.vx,p.vy));const lim=30*a+1;const v=Math.hypot(p.vx,p.vy);if(v>lim){p.vx*=lim/v;p.vy*=lim/v}p.x+=p.vx*.5;p.y+=p.vy*.5;p.vx*=.6;p.vy*=.6})}
}
// ---------- 그리기 ----------
let view={x:0,y:0,k:1};
function applyView(){$('vp').setAttribute('transform',`translate(${W()/2+view.x},${H()/2+view.y}) scale(${view.k})`)}
function draw(){
 const deg={};edges.forEach(e=>{deg[e.a]=(deg[e.a]||0)+e.ev.length;deg[e.b]=(deg[e.b]||0)+e.ev.length});
 const nb=new Set(sel?[sel,...(adj[sel]||[]).map(e=>e.a===sel?e.b:e.a)]:[]);const q=$('q').value.trim();
 $('E').innerHTML=edges.map((e,i)=>{const p=pos[e.a],r=pos[e.b];const cls=sel?((e.a===sel||e.b===sel)?'hl':'dim'):'';
  return `<line class="edge ${cls}" data-i="${i}" x1="${p.x}" y1="${p.y}" x2="${r.x}" y2="${r.y}" stroke-width="${1+1.6*Math.min(e.ev.length,6)}"/>`}).join('');
 $('N').innerHTML=D.P.map(r=>{const p=pos[r.id];const rad=5+2.2*Math.sqrt(deg[r.id]||0);const dim=(sel&&!nb.has(r.id))||(q&&!r.id.includes(q));
  return `<g class="node ${r.id===sel?'sel':''} ${dim?'dim':''}" data-id="${esc(r.id)}" transform="translate(${p.x},${p.y})"><circle r="${rad}" fill="${colorOf(r)}"/><text x="${rad+2}" y="3">${esc(short(r))}</text></g>`}).join('');
 applyView();
}
// ---------- 상호작용 ----------
const svg=$('svg');let drag=null;
svg.addEventListener('wheel',e=>{e.preventDefault();const k=Math.exp(-e.deltaY*.0015);const rect=svg.getBoundingClientRect();const mx=e.clientX-rect.left-W()/2-view.x,my=e.clientY-rect.top-H()/2-view.y;view.x-=mx*(k-1);view.y-=my*(k-1);view.k*=k;applyView()},{passive:false});
svg.addEventListener('mousedown',e=>{const n=e.target.closest('.node');drag=n?{node:n.dataset.id,sx:e.clientX,sy:e.clientY,moved:false}:{pan:true,sx:e.clientX,sy:e.clientY,vx:view.x,vy:view.y,moved:false}});
window.addEventListener('mousemove',e=>{
 const tip=$('tip');const n=e.target.closest&&e.target.closest('.node'),ed=e.target.classList&&e.target.classList.contains('edge');const rect=$('gwrap').getBoundingClientRect();
 if(n){const r=PI[n.dataset.id];tip.style.display='block';tip.innerHTML=`<b>${esc(r.id)}</b><br>${esc(r['유형'])} · ${(adj[r.id]||[]).length}개 문항과 연결`}
 else if(ed){const E=edges[+e.target.dataset.i];tip.style.display='block';tip.innerHTML=`${esc(E.a)} ↔ ${esc(E.b)}<br>유사 항목 쌍 ${E.ev.length}개: ${esc(E.ev.map(s=>D.I[s.x].lb+' ~ '+D.I[s.y].lb).slice(0,3).join(' / '))}`}
 else tip.style.display='none';
 tip.style.left=(e.clientX-rect.left+14)+'px';tip.style.top=(e.clientY-rect.top+10)+'px';
 if(!drag)return;const dx=e.clientX-drag.sx,dy=e.clientY-drag.sy;if(Math.abs(dx)+Math.abs(dy)>3)drag.moved=true;
 if(drag.pan){view.x=drag.vx+dx;view.y=drag.vy+dy;applyView()}else if(drag.moved){const p=pos[drag.node];p.x+=dx/view.k;p.y+=dy/view.k;drag.sx=e.clientX;drag.sy=e.clientY;draw()}});
window.addEventListener('mouseup',e=>{if(drag&&!drag.moved){const n=e.target.closest&&e.target.closest('.node');if(n)select(n.dataset.id);else if(e.target.classList&&e.target.classList.contains('edge'))showEdge(edges[+e.target.dataset.i]);else if(drag.pan&&e.target.closest&&e.target.closest('svg')){sel=null;draw()}}drag=null});
// ---------- 패널: 스키마 ----------
function chain(c){if(!c||!c.length)return '<span class="lbl">사슬</span> <span style="color:var(--mute)">없음 (0단계)</span>';return `<div class="lbl">사슬 (${c.length-1}단계)</div><div class="chain">${c.map(s=>`<span class="s">${T(s)}</span>`).join('<span class="a">→</span>')}</div>`}
function refs(a){return (a||[]).map(x=>`<span class="ref">${esc(x)}</span>`).join('')}
function simsOf(key){return D.S.filter(s=>(s.x===key||s.y===key)&&CR[s.c]>=+$('conf').value&&(!$('cross').checked||s.cr==='양방향')).map(s=>({...s,o:s.x===key?s.y:s.x})).sort((a,b)=>CR[b.c]-CR[a.c])}
function card(kind,x,extra,pid){const key=pid+'/'+x.id;const it=D.I[key];let sims='';
 if(it){const L=simsOf(key);sims=`<div class="sims"><span class="lbl">논리 요약</span> <b>${esc(it.lb)}</b> — ${esc(it.sm)}<br><span class="lbl">유사 연결 ${L.length}</span> ${L.map(s=>`<a data-go="${esc(D.I[s.o].p)}" title="${esc(s.sh)}">${esc(s.o)}</a><span class="conf c-${s.c}">${s.c}</span>`).join(' · ')||'<span style="color:var(--mute)">없음</span>'}</div>`}
 return `<div class="card"><div class="hd"><span class="tag t-${kind}">${esc(x.id)}</span>${x['조건번호']?`<b>${esc(x['조건번호'])}</b>`:''}${extra||''}</div>
 <div class="row"><span class="lbl">원문</span> ${T(x['원문'])}</div>${x['해석된꼴']!==undefined?`<div class="row"><span class="lbl">해석된 꼴</span> ${T(x['해석된꼴'])}</div>`:''}
 ${x['사슬']!==undefined?`<div class="row">${chain(x['사슬'])}</div>`:''}${sims}</div>`}
function evHTML(s,from){const a=from&&D.I[s.y].p===from?s.y:s.x,b=a===s.x?s.y:s.x;const A=D.I[a],B=D.I[b];
 return `<div class="ev"><span class="lbx">${esc(s.sh||'(공유 논리 미기재)')}</span><span class="conf c-${s.c}">${s.c}</span><span class="cr">교차 ${esc(s.cr)}</span>
 <div class="pair"><div><span class="ref">${esc(a)}</span> <b>${esc(A.lb)}</b><br>${T(A.o)}</div><div><span class="ref">${esc(b)}</span> <b>${esc(B.lb)}</b><br>${T(B.o)}</div></div>
 ${s.d?`<div><span class="lbl">차이</span> ${esc(s.d)}</div>`:''}<div><span class="lbl">근거</span> ${esc(s.r)}</div></div>`}
function select(id){sel=id;draw();const r=PI[id],p=r._p;
 const ex={};(r.exclusions||[]).forEach(e=>{(ex[e['대상갈래']]=ex[e['대상갈래']]||[]).push(e)});const keep=new Set(r['남은갈래']||[]);
 const N=(adj[id]||[]).map(e=>({o:e.a===id?e.b:e.a,ev:e.ev})).sort((a,b)=>b.ev.length-a.ev.length);
 let h=`<h1 class="t">${esc(r.id)}</h1><div class="meta">${esc(p.subject)} ${p.number}번 · ${p.score}점 · 정답 ${esc(p.answer)}</div>
 <div class="badges"><span>유형: ${esc(r['유형'])}</span><span>총 번역 ${r['총번역수']}</span><span>출력: ${esc(r['출력'])}</span></div>
 <h2>${mode==='파생 대상'?'소재(파생 대상)':'숨은 조건'}로 연결된 문항 ${N.length}</h2>`+
 (N.length?N.map(n=>`<div class="nbr"><a class="go" data-go="${esc(n.o)}">${esc(n.o)}</a> <span style="color:var(--mute)">· ${esc(PI[n.o]['유형'])} · 유사 항목 쌍 ${n.ev.length}</span>${n.ev.map(s=>evHTML(s,null)).join('')}</div>`).join(''):'<div class="meta">현재 기준에서 연결 없음</div>')+
 `<h2>문항</h2><div class="card prob">${T(p.problem)}${p.choices&&p.choices.length?'<br><br>'+p.choices.map((c,i)=>'①②③④⑤'[i]+' '+T(c)).join('&emsp;'):''}</div>
 <details><summary>원본 이미지</summary><img class="orig" src="${esc(r._img)}" loading="lazy"></details>`;
 h+=`<h2>1. 미지 대상</h2>`+(r.unknowns.length?r.unknowns.map(x=>card('U',x,`<span style="color:var(--mute)">${esc(x['종류']||'')} · 자유도 ${esc(x['자유도'])}</span>`,id)).join(''):'<div class="meta">없음</div>');
 if(r.givens&&r.givens.length)h+=`<h2>1-2. 주어진 재료</h2>`+r.givens.map(x=>card('M',x,'',id)).join('');
 h+=`<h2>2. 파생 대상</h2>`+(r.derived.length?r.derived.map(x=>card('D',x,`<span class="lbl" style="min-width:0">재료</span>${refs(x['재료'])}`,id)).join(''):'<div class="meta">없음</div>');
 h+=`<h2>3. 숨은 조건</h2>`+(r.hidden_conditions.length?r.hidden_conditions.map(x=>card('H',x,`<span class="lbl" style="min-width:0">대상</span>${refs(x['대상'])}<span style="color:var(--mute)">겨냥 ${esc(x['겨냥'])}</span>`,id)).join(''):'<div class="meta">없음</div>');
 h+=`<h2>4. 직접 조건</h2>`+(r.direct_conditions.length?r.direct_conditions.map(x=>card('C',x,`<span class="lbl" style="min-width:0">대상</span>${refs(x['대상'])}`,id)).join(''):'<div class="meta">없음</div>');
 h+=`<h2>6·7. 분기와 배제</h2>`;if(!r.branches.length)h+='<div class="meta">분기 없음</div>';
 r.branches.forEach(b=>{h+=`<div class="branch"><div class="hd"><span class="tag t-B">${esc(b.id)}</span> <b>${T(b['나누는기준'])}</b> <span style="color:var(--mute)">· 출처 ${esc(b['출처'])}</span></div><div class="row"><span class="lbl">여는 계기</span> ${T(b['여는계기'])} ${refs(b['여는근거'])}</div>`;
  b['갈래'].forEach(g=>{const E=ex[g.id];h+=`<div class="leaf ${E?'ex':(keep.has(g.id)?'keep':'')}"><span class="ref">${esc(g.id)}</span><span class="ln">${T(g['내용'])}</span>${keep.has(g.id)?' <b style="color:#047857">✔ 남음</b>':''}${E?E.map(e=>`<div class="exl">✘ 배제 · ${esc(e['근거'])} · 사용 조건 ${refs(e['사용조건'])}<br>${T(e['배제논리'])}</div>`).join(''):''}</div>`});h+='</div>'});
 h+=`<h2>8~10. 끝 상태 · 단서 · 출력</h2><div class="card"><table class="kv"><tr><td>이산 끝 상태</td><td>${esc(r['이산끝'])}</td></tr><tr><td>단서</td><td>${(r['단서']||[]).length?r['단서'].map(c=>`• ${T(c['내용'])}`).join('<br>'):'없음'}</td></tr><tr><td>연속 끝 상태</td><td>${esc(r['연속끝'])}</td></tr><tr><td>출력</td><td>${esc(r['출력'])} — ${T(r['출력내용'])}</td></tr></table></div>`;
 if(r['비고'])h+=`<h2>비고</h2><div class="note">${T(r['비고'])}</div>`;
 render(h)}
function showEdge(E){sel=null;draw();render(`<h1 class="t">${esc(E.a)} ↔ ${esc(E.b)}</h1><div class="meta">${mode} 기준 유사 항목 쌍 ${E.ev.length}개</div>
 <div><a class="go" data-go="${esc(E.a)}">${esc(E.a)} 열기</a> · <a class="go" data-go="${esc(E.b)}">${esc(E.b)} 열기</a></div>${E.ev.map(s=>evHTML(s,null)).join('')}`)}
function render(h){$('panel').innerHTML=h;$('panel').scrollTop=0;document.querySelectorAll('#panel [data-go]').forEach(a=>a.onclick=()=>select(a.dataset.go));
 renderMathInElement($('panel'),{delimiters:[{left:'$$',right:'$$',display:true},{left:'$',right:'$',display:false}],throwOnError:false})}
// ---------- 컨트롤 ----------
function refresh(relayout){build();if(relayout)layout(400);legend();draw();if(sel)select(sel)}
document.querySelectorAll('#mode button').forEach(b=>b.onclick=()=>{mode=b.dataset.m;document.querySelectorAll('#mode button').forEach(x=>x.classList.toggle('on',x===b));refresh(true)});
['conf','cross','minw'].forEach(id=>$(id).onchange=()=>refresh(true));$('color').onchange=()=>refresh(false);$('q').oninput=()=>draw();
window.addEventListener('resize',applyView);
document.querySelector('#mode button').classList.add('on');refresh(true);
</script></body></html>"""

if __name__ == "__main__":
    main()
