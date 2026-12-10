"""스키마 v0.3 추출 결과를 브라우저에서 볼 수 있는 단일 HTML 뷰어로 만든다.

사용: python3 tools/render/build_schema_viewer.py
출력: data/processed/killer/schema_v03/viewer.html (KaTeX는 같은 폴더 assets/katex에 복사)
"""
import json, os, shutil, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
SD = ROOT / "data/processed/killer/schema_v03"
KATEX_SRC = ROOT / "tools/render/node_modules/katex/dist"
KATEX_DST = SD / "assets/katex"

def main():
    probs = {}
    for k in range(9):
        for l in open(SD / f"input_{k}.jsonl"):
            d = json.loads(l)
            probs[d["id"]] = d
    recs = []
    for l in open(SD / "all.jsonl"):
        r = json.loads(l)
        p = probs[r["id"]]
        r["_p"] = {k: p[k] for k in ["year", "exam", "subject", "number", "score", "answer", "problem", "choices", "figure_description"]}
        r["_img"] = f"../problems/{r['id'].replace(' ', '')}/original.png"
        recs.append(r)

    if not KATEX_DST.exists():
        KATEX_DST.mkdir(parents=True)
        for name in ["katex.min.css", "katex.min.js"]:
            shutil.copy(KATEX_SRC / name, KATEX_DST / name)
        shutil.copy(KATEX_SRC / "contrib/auto-render.min.js", KATEX_DST / "auto-render.min.js")
        shutil.copytree(KATEX_SRC / "fonts", KATEX_DST / "fonts")

    data = json.dumps(recs, ensure_ascii=False).replace("</", "<\\/")
    html = TEMPLATE.replace("__DATA__", data)
    (SD / "viewer.html").write_text(html, encoding="utf-8")
    print("wrote", SD / "viewer.html", len(recs))

TEMPLATE = r"""<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8">
<title>미적분I 킬러 스키마 v0.3 뷰어</title>
<link rel="stylesheet" href="assets/katex/katex.min.css">
<script src="assets/katex/katex.min.js"></script>
<script src="assets/katex/auto-render.min.js"></script>
<style>
:root{--bg:#f6f7f9;--card:#fff;--ink:#1d2330;--mute:#6b7280;--line:#e5e7eb;--acc:#2f5bd3;--hid:#b45309;--dir:#047857;--der:#7c3aed;--unk:#2563eb;--bad:#b91c1c}
*{box-sizing:border-box}body{margin:0;font-family:-apple-system,"Apple SD Gothic Neo","Noto Sans KR",sans-serif;color:var(--ink);background:var(--bg);font-size:14px;line-height:1.55}
#wrap{display:grid;grid-template-columns:330px 1fr;height:100vh}
#side{border-right:1px solid var(--line);background:var(--card);display:flex;flex-direction:column;min-height:0}
#filters{padding:12px;border-bottom:1px solid var(--line);display:grid;gap:6px}
#filters input,#filters select{width:100%;padding:6px 8px;border:1px solid var(--line);border-radius:6px;font:inherit}
#count{color:var(--mute);font-size:12px}
#list{overflow:auto;flex:1}
.item{padding:8px 12px;border-bottom:1px solid var(--line);cursor:pointer}
.item:hover{background:#f3f6ff}.item.on{background:#e8eeff}
.item .t{font-weight:600}.item .m{font-size:12px;color:var(--mute)}
#main{overflow:auto;padding:20px 28px 60px}
h1{font-size:20px;margin:0 0 4px}h2{font-size:15px;margin:22px 0 8px;padding-bottom:4px;border-bottom:2px solid var(--line)}
.meta{color:var(--mute);margin-bottom:12px}
.badges span{display:inline-block;margin:0 6px 6px 0;padding:2px 8px;border-radius:999px;background:#eef2ff;color:#3730a3;font-size:12px}
.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:12px 14px;margin:8px 0}
.card .hd{display:flex;gap:8px;align-items:center;margin-bottom:6px;flex-wrap:wrap}
.tag{font-size:11px;font-weight:700;padding:1px 7px;border-radius:5px;color:#fff}
.t-U{background:var(--unk)}.t-M{background:#64748b}.t-D{background:var(--der)}.t-H{background:var(--hid)}.t-C{background:var(--dir)}.t-B{background:#0f766e}
.lbl{display:inline-block;min-width:70px;color:var(--mute);font-size:12px;vertical-align:top}
.row{margin:3px 0}
.chain{display:flex;flex-wrap:wrap;align-items:center;gap:4px;margin-top:4px}
.chain .s{background:#fafafa;border:1px solid var(--line);border-radius:6px;padding:3px 7px}
.chain .a{color:var(--mute)}
.prob{white-space:pre-wrap}
.ref{font-family:ui-monospace,monospace;font-size:12px;background:#f1f5f9;padding:0 5px;border-radius:4px;margin-right:3px}
.branch{border-left:3px solid #0f766e;padding-left:10px;margin:8px 0}
.leaf{margin:4px 0;padding:6px 8px;border-radius:6px;border:1px solid var(--line)}
.leaf.ex{background:#fef2f2;border-color:#fecaca}.leaf.keep{background:#ecfdf5;border-color:#a7f3d0}
.leaf.ex .ln{color:#7f1d1d;opacity:.75}
.exl{font-size:13px;margin-top:4px;color:#7f1d1d}
.note{background:#fffbeb;border:1px solid #fde68a;border-radius:8px;padding:8px 12px}
img.orig{max-width:100%;border:1px solid var(--line);border-radius:6px;background:#fff}
details summary{cursor:pointer;color:var(--acc)}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:16px}
@media(max-width:1200px){.grid2{grid-template-columns:1fr}}
table.kv td{padding:3px 10px 3px 0;vertical-align:top}table.kv td:first-child{color:var(--mute);white-space:nowrap}
</style></head><body>
<div id="wrap">
<div id="side">
 <div id="filters">
  <input id="q" placeholder="검색 (id, 원문, 해석된 꼴, 비고)">
  <select id="fType"><option value="">유형: 전체</option></select>
  <select id="fNum"><option value="">번호: 전체</option></select>
  <select id="fSub"><option value="">과목: 전체</option></select>
  <div id="count"></div>
 </div>
 <div id="list"></div>
</div>
<div id="main"></div>
</div>
<script>
const D=__DATA__;
const esc=s=>String(s??'').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
const T=s=>esc(s); // KaTeX auto-render runs afterwards
const $=id=>document.getElementById(id);
function opts(sel,vals){[...new Set(vals)].sort((a,b)=>String(a).localeCompare(String(b),'ko',{numeric:true})).forEach(v=>{const o=document.createElement('option');o.value=v;o.textContent=v;sel.appendChild(o)})}
opts($('fType'),D.map(r=>r['유형']));opts($('fNum'),D.map(r=>r._p.number));opts($('fSub'),D.map(r=>r._p.subject));
let cur=null;
function hay(r){return JSON.stringify(r).toLowerCase()}
function renderList(){
 const q=$('q').value.trim().toLowerCase(),t=$('fType').value,n=$('fNum').value,s=$('fSub').value;
 const L=D.filter(r=>(!q||hay(r).includes(q))&&(!t||r['유형']===t)&&(!n||String(r._p.number)===n)&&(!s||r._p.subject===s));
 $('count').textContent=`${L.length} / ${D.length} 문항`;
 $('list').innerHTML=L.map(r=>`<div class="item${r.id===cur?' on':''}" data-id="${esc(r.id)}"><div class="t">${esc(r.id)}</div><div class="m">${esc(r['유형'])} · 번역 ${r['총번역수']} · 분기 ${r.branches.length} · 배제 ${r.exclusions.length}</div></div>`).join('');
 document.querySelectorAll('.item').forEach(el=>el.onclick=()=>show(el.dataset.id));
}
function chain(c){if(!c||!c.length)return '<span class="lbl">사슬</span> <span style="color:var(--mute)">없음 (0단계)</span>';
 return `<div class="lbl">사슬 (${c.length-1}단계)</div><div class="chain">${c.map(s=>`<span class="s">${T(s)}</span>`).join('<span class="a">→</span>')}</div>`}
function refs(a){return (a||[]).map(x=>`<span class="ref">${esc(x)}</span>`).join('')}
function card(kind,x,extra=''){
 return `<div class="card" id="n-${esc(x.id)}"><div class="hd"><span class="tag t-${kind}">${esc(x.id)}</span>${x['조건번호']?`<b>${esc(x['조건번호'])}</b>`:''}${extra}</div>
 <div class="row"><span class="lbl">원문</span> ${T(x['원문'])}</div>
 ${x['해석된꼴']!==undefined?`<div class="row"><span class="lbl">해석된 꼴</span> ${T(x['해석된꼴'])}</div>`:''}
 ${x['사슬']!==undefined?`<div class="row">${chain(x['사슬'])}</div>`:''}
 ${x['비고']?`<div class="row"><span class="lbl">비고</span> ${T(x['비고'])}</div>`:''}</div>`}
function show(id){
 cur=id;const r=D.find(x=>x.id===id),p=r._p;
 const ex={};(r.exclusions||[]).forEach(e=>{(ex[e['대상갈래']]=ex[e['대상갈래']]||[]).push(e)});
 const keep=new Set(r['남은갈래']||[]);
 let h=`<h1>${esc(r.id)}</h1><div class="meta">${esc(p.subject)} ${p.number}번 · ${p.score}점 · 정답 ${esc(p.answer)}</div>
 <div class="badges"><span>유형: ${esc(r['유형'])}</span><span>총 번역 ${r['총번역수']}</span><span>이산 끝: ${esc(r['이산끝'])}</span><span>연속 끝: ${esc(r['연속끝'])}</span><span>출력: ${esc(r['출력'])}</span></div>
 <div class="grid2"><div><h2>문항</h2><div class="card prob">${T(p.problem)}${p.choices&&p.choices.length?'<br><br>'+p.choices.map((c,i)=>'①②③④⑤'[i]+' '+T(c)).join('&emsp;'):''}</div>
 ${p.figure_description?`<div class="card"><span class="lbl">그림</span> ${T(p.figure_description)}</div>`:''}</div>
 <div><h2>원본 이미지</h2><details open><summary>펼치기/접기</summary><img class="orig" src="${esc(r._img)}" loading="lazy"></details></div></div>`;
 h+=`<h2>1. 미지 대상</h2>`+(r.unknowns.length?r.unknowns.map(x=>card('U',x,`<span>${esc(x['종류']||'')}</span><span style="color:var(--mute)">자유도 ${esc(x['자유도'])}${x['주어진정보']?' · '+T(x['주어진정보']):''}${x['출처']?' · 출처 '+T(x['출처']):''}</span>`)).join(''):'<div class="meta">없음</div>');
 if(r.givens&&r.givens.length)h+=`<h2>1-2. 주어진 재료</h2>`+r.givens.map(x=>card('M',x)).join('');
 h+=`<h2>2. 파생 대상</h2>`+(r.derived.length?r.derived.map(x=>card('D',x,`<span class="lbl" style="min-width:0">재료</span>${refs(x['재료'])}`)).join(''):'<div class="meta">없음</div>');
 h+=`<h2>3. 숨은 조건</h2>`+(r.hidden_conditions.length?r.hidden_conditions.map(x=>card('H',x,`<span class="lbl" style="min-width:0">대상</span>${refs(x['대상'])}<span style="color:var(--mute)">겨냥 ${esc(x['겨냥'])}</span>`)).join(''):'<div class="meta">없음</div>');
 h+=`<h2>4. 직접 조건</h2>`+(r.direct_conditions.length?r.direct_conditions.map(x=>card('C',x,`<span class="lbl" style="min-width:0">대상</span>${refs(x['대상'])}<span style="color:var(--mute)">겨냥 ${esc(x['겨냥'])}</span>`)).join(''):'<div class="meta">없음</div>');
 h+=`<h2>6·7. 분기와 배제</h2>`;
 if(!r.branches.length)h+='<div class="meta">분기 없음</div>';
 r.branches.forEach(b=>{h+=`<div class="branch"><div class="hd"><span class="tag t-B">${esc(b.id)}</span> <b>${T(b['나누는기준'])}</b> <span style="color:var(--mute)">· 출처 ${esc(b['출처'])}${b['상위갈래']?' · 상위 갈래 '+esc(b['상위갈래']):''}</span></div>
  <div class="row"><span class="lbl">여는 계기</span> ${T(b['여는계기'])} ${refs(b['여는근거'])}</div>`;
  b['갈래'].forEach(g=>{const E=ex[g.id];const cls=E?'ex':(keep.has(g.id)?'keep':'');
   h+=`<div class="leaf ${cls}"><span class="ref">${esc(g.id)}</span><span class="ln">${T(g['내용'])}</span>${keep.has(g.id)?' <b style="color:#047857">✔ 남음</b>':''}
   ${E?E.map(e=>`<div class="exl">✘ 배제 · ${esc(e['근거'])} · 사용 조건 ${refs(e['사용조건'])}<br>${T(e['배제논리'])}</div>`).join(''):''}</div>`});
  h+='</div>'});
 if(r['충분조건확인'])h+=`<div class="card"><span class="lbl">충분조건 확인</span> ${T(r['충분조건확인'])}</div>`;
 h+=`<h2>8~10. 끝 상태 · 단서 · 출력</h2><div class="card"><table class="kv">
 <tr><td>이산 끝 상태</td><td>${esc(r['이산끝'])}</td></tr>
 <tr><td>단서</td><td>${(r['단서']||[]).length?r['단서'].map(c=>`• ${T(c['내용'])} <span style="color:var(--mute)">(${T(c['근거'])})</span>`).join('<br>'):'없음'}</td></tr>
 <tr><td>연속 끝 상태</td><td>${esc(r['연속끝'])}</td></tr>
 <tr><td>비명시 상수</td><td>${(r['비명시상수']||[]).map(T).join(', ')||'-'}</td></tr>
 <tr><td>잔여 무관 자유도</td><td>${(r['잔여무관자유도']||[]).map(T).join(', ')||'-'}</td></tr>
 <tr><td>출력</td><td>${esc(r['출력'])} — ${T(r['출력내용'])}</td></tr></table></div>`;
 if(r['비고'])h+=`<h2>비고</h2><div class="note">${T(r['비고'])}</div>`;
 $('main').innerHTML=h;$('main').scrollTop=0;
 renderMathInElement($('main'),{delimiters:[{left:'$$',right:'$$',display:true},{left:'$',right:'$',display:false}],throwOnError:false});
 renderList();
}
['q','fType','fNum','fSub'].forEach(i=>$(i).addEventListener('input',renderList));
renderList();show(D[0].id);
</script></body></html>"""

if __name__ == "__main__":
    main()
