"""체크리스트 v1을 필터·검색 가능한 HTML로 만든다. 출력: data/processed/killer/checklist/checklist_v1.html"""
import json, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT / "tools/checklist"))
import render_md as R  # 통계(S0, S1, N)와 항목 재사용
m = R.m
items = []
for i in m.ITEMS:
    items.append({**{k: i.get(k, "") for k in ("id", "cat", "level", "pri", "applies", "how", "q", "pass_", "fail", "src", "scope")},
                  "stat": R.rate(i) if i.get("scope") != "범위밖" else "범위 밖"})
D = {"items": items, "cats": m.CATS, "scope": m.SCOPE, "changes": m.CHANGES, "out": m.OUT_OF_SCOPE}
T = r"""<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>문항 검수 체크리스트 v1</title><style>
body{margin:0;font-family:-apple-system,"Apple SD Gothic Neo","Noto Sans KR",sans-serif;font-size:14px;line-height:1.6;color:#1d2330;background:#f6f7f9}
header{position:sticky;top:0;background:#fff;border-bottom:1px solid #e5e7eb;padding:10px 20px;display:flex;gap:10px;flex-wrap:wrap;align-items:center;z-index:2}
h1{font-size:17px;margin:0 8px 0 0}.seg{display:inline-flex;border:1px solid #cbd5e1;border-radius:8px;overflow:hidden}.seg button{border:0;background:#fff;padding:4px 11px;font:inherit;cursor:pointer}.seg button.on{background:#1d2330;color:#fff}
input,select{font:inherit;padding:3px 8px;border:1px solid #d1d5db;border-radius:6px}main{max-width:1200px;padding:14px 24px 80px}
.note{color:#6b7280;font-size:13px}h2{font-size:16px;margin:22px 0 8px;border-bottom:2px solid #e5e7eb;padding-bottom:3px}
.card{background:#fff;border:1px solid #e5e7eb;border-left:5px solid #f59e0b;border-radius:8px;padding:9px 13px;margin:8px 0}.card.H{border-left-color:#dc2626}
.tag{display:inline-block;font-size:11px;font-weight:700;border-radius:5px;padding:0 7px;margin-right:4px}.tH{background:#fee2e2;color:#991b1b}.tS{background:#fef3c7;color:#92400e}.tm{background:#f1f5f9;color:#334155}
.q{font-weight:700;margin:3px 0}.row{margin:2px 0}.ok{color:#166534}.ng{color:#991b1b}.st{font-size:12px;color:#475569;background:#f8fafc;border-radius:5px;padding:1px 6px;display:inline-block;margin-top:3px}
table{border-collapse:collapse;background:#fff;font-size:13px}td,th{border:1px solid #e5e7eb;padding:4px 8px;vertical-align:top}th{background:#f8fafc}
</style></head><body><header><h1>문항 검수 체크리스트 v1</h1>
<span class="seg" id="lv"><button data-v="all" class="on">전체</button><button data-v="H">하드</button><button data-v="S">소프트</button></span>
<select id="cat"><option value="">모든 카테고리</option></select><input id="q" placeholder="검색 (예: 미분가능, 단서, F1)" size="28"><span class="note" id="cnt"></span></header>
<main><p class="note" id="scope"></p><div id="list"></div><h2>범위 밖으로 뺀 항목</h2><div id="out"></div><h2>v0 → v1 변경 이력</h2><div id="chg"></div></main>
<script>const D=__DATA__;const $=i=>document.getElementById(i);const e=s=>String(s??'').replace(/&/g,'&amp;').replace(/</g,'&lt;');let lv='all';
$('scope').textContent='범위: '+D.scope;Object.entries(D.cats).forEach(([k,v])=>$('cat').innerHTML+=`<option value="${k}">${k}. ${e(v)}</option>`);
function draw(){const q=$('q').value.trim(),c=$('cat').value;let h='',n=0,cur='';
D.items.filter(i=>i.scope!=='범위밖'&&(lv==='all'||i.level===lv)&&(!c||i.cat===c)&&(!q||JSON.stringify(i).includes(q))).forEach(i=>{n++;
if(i.cat!==cur){cur=i.cat;h+=`<h2>${i.cat}. ${e(D.cats[i.cat])}</h2>`}
h+=`<div class="card ${i.level}"><span class="tag t${i.level}">${i.level==='H'?'하드':'소프트·'+i.pri}</span><b>${i.id}</b> <span class="tag tm">적용: ${e(i.applies)}</span><span class="tag tm">판정: ${e(i.how)}</span>
<div class="q">${e(i.q)}</div><div class="row ok">✅ ${e(i.pass_)}</div><div class="row ng">❌ ${e(i.fail)}</div><div class="note">근거: ${e(i.src)}</div><span class="st">기출 검증 · ${e(i.stat).replace(/\*\*/g,'')}</span></div>`});
$('list').innerHTML=h;$('cnt').textContent=n+'개 항목'}
$('out').innerHTML=D.items.filter(i=>i.scope==='범위밖').map(i=>`<div class="row"><b>${i.id}</b> ${e(i.q)} <span class="note">— ${e(D.out[i.id])}</span></div>`).join('');
$('chg').innerHTML='<table><tr><th>항목</th><th>바꾼 것</th><th>이유</th></tr>'+D.changes.map(c=>`<tr><td>${c[0]}</td><td>${e(c[1])}</td><td>${e(c[2])}</td></tr>`).join('')+'</table>';
document.querySelectorAll('#lv button').forEach(b=>b.onclick=()=>{lv=b.dataset.v;document.querySelectorAll('#lv button').forEach(x=>x.classList.toggle('on',x===b));draw()});
$('cat').onchange=draw;$('q').oninput=draw;draw();</script></body></html>"""
out = ROOT / "data/processed/killer/checklist/checklist_v1.html"
out.write_text(T.replace("__DATA__", json.dumps(D, ensure_ascii=False).replace("</", "<\\/"))); print(out)
