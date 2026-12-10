"""생성 실험(gen_exp/exp1~3) 결과 뷰어.
탭: 최종 조합 | 실험1 파생 대상 | 실험2 미지 대상 | 실험3 숨은 조건
사용: python3 tools/render/build_gen_viewer.py   (실험이 일부만 끝나도 있는 만큼 렌더링)
출력: data/processed/killer/gen_exp/gen_viewer.html
"""
import json, sqlite3, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
SD = ROOT / "data/processed/killer/schema_v03"; G = ROOT / "data/processed/killer/gen_exp"
sys.path.insert(0, str(ROOT / "tools/gen"))
from exp1_derived import BASES
from common import base_pack

L = lambda n: json.loads((G / n).read_text()) if (G / n).exists() else None


def main():
    c = sqlite3.connect(SD / "calc1_killer.sqlite"); c.row_factory = sqlite3.Row
    DBI = {r["key"]: {"o": r["원문"], "i": r["해석된꼴"], "k": r["kind"]} for r in c.execute("SELECT key,원문,해석된꼴,kind FROM items")}
    data = {"bases": [], "DBI": DBI}
    for b in BASES:
        bp = base_pack(b)
        B = {"id": b, "problem": bp["problem"], "img": f"../problems/{b}/original.png",
             "base_derived": bp["base_derived"], "linked_derived": bp["linked_derived"], "banned_n": len(bp["banned_hidden"]),
             "exp1": {}, "exp1_eval": None, "exp2": {}, "exp2_eval": None, "exp3": []}
        for m in "ABCD":
            g = L(f"exp1_gen_{b}_{m}.json")
            if g: B["exp1"][m] = {"final": g["final"], "cost": g.get("cost"), "log": g.get("log")}
        B["exp1_eval"] = L(f"exp1_eval_{b}.json")
        for m in "ABC":
            g = L(f"exp2_gen_{b}_{m}.json")
            if g: B["exp2"][m] = g
        B["exp2_eval"] = L(f"exp2_eval_{b}.json")
        for ci, combo in enumerate(L(f"exp3_combos_{b}.json") or []):
            E = {"combo": combo, "gen": {}, "eval": L(f"exp3_eval_{b}_c{ci}.json")}
            for m in "ABCD":
                g = L(f"exp3_gen_{b}_c{ci}_{m}.json")
                if g: E["gen"][m] = {"final": g["final"], "cost": g.get("cost")}
            B["exp3"].append(E)
        data["bases"].append(B)
    s = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    (G / "gen_viewer.html").write_text(TEMPLATE.replace("__DATA__", s), encoding="utf-8")
    print("wrote", G / "gen_viewer.html")


TEMPLATE = r"""<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>생성 실험 결과</title>
<link rel="stylesheet" href="../schema_v03/assets/katex/katex.min.css"><script src="../schema_v03/assets/katex/katex.min.js"></script><script src="../schema_v03/assets/katex/auto-render.min.js"></script>
<style>
:root{--line:#e5e7eb;--mute:#6b7280;--acc:#2f5bd3}
*{box-sizing:border-box}body{margin:0;font-family:-apple-system,"Apple SD Gothic Neo","Noto Sans KR",sans-serif;font-size:14px;line-height:1.6;color:#1d2330;background:#f6f7f9}
header{position:sticky;top:0;z-index:5;background:#fff;border-bottom:1px solid var(--line);padding:10px 20px;display:flex;gap:14px;align-items:center;flex-wrap:wrap}
header h1{font-size:17px;margin:0}
.seg{display:inline-flex;border:1px solid #cbd5e1;border-radius:8px;overflow:hidden}.seg button{border:none;background:#fff;padding:5px 12px;font:inherit;cursor:pointer}.seg button.on{background:#1d2330;color:#fff}
header label{font-size:12px}header select{font:inherit;padding:2px 6px;border:1px solid #d1d5db;border-radius:6px}
main{padding:16px 24px 80px;max-width:1500px}
h2{font-size:17px;margin:26px 0 10px;padding-bottom:4px;border-bottom:2px solid var(--line)}h3{font-size:15px;margin:18px 0 8px}
.card{background:#fff;border:1px solid var(--line);border-radius:10px;padding:12px 14px;margin:10px 0}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(440px,1fr));gap:12px}
.lbl{display:block;color:var(--mute);font-size:11px;font-weight:700;margin-top:6px}
.chain{display:flex;flex-wrap:wrap;gap:4px;align-items:center}.chain .s{background:#fafafa;border:1px solid var(--line);border-radius:6px;padding:1px 6px}.chain .a{color:#9ca3af}
.m{display:inline-block;font-weight:800;color:#fff;border-radius:6px;padding:0 8px;font-size:12px}.mA{background:#64748b}.mB{background:#2563eb}.mC{background:#7c3aed}.mD{background:#db2777}
.sc{display:flex;flex-wrap:wrap;gap:4px;margin:6px 0}.sc span{font-size:12px;border-radius:5px;padding:0 6px;background:#f1f5f9}
.good{background:#dcfce7!important;color:#166534}.bad{background:#fee2e2!important;color:#991b1b}
.pass{border:2px solid #16a34a}
.ref{font-family:ui-monospace,monospace;font-size:12px;background:#f1f5f9;padding:0 5px;border-radius:4px;cursor:help}
table.sum{border-collapse:collapse;background:#fff}table.sum td,table.sum th{border:1px solid var(--line);padding:4px 10px;text-align:center}table.sum th{background:#f8fafc}
.prob{white-space:pre-wrap}img.orig{max-width:100%;border:1px solid var(--line);border-radius:6px}
details summary{cursor:pointer;color:var(--acc)}
.bundle{border-left:5px solid #7c3aed}
.note{color:var(--mute);font-size:13px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:12px}
</style></head><body>
<header><h1>생성 실험 결과</h1>
<span class="seg" id="tab"><button data-t="bundle">최종 조합</button><button data-t="e1">실험1 파생 대상</button><button data-t="e2">실험2 미지 대상</button><button data-t="e3">실험3 숨은 조건</button></span>
<label>베이스 <select id="base"></select></label>
<label>방식 <select id="meth"><option value="">전체</option><option>A</option><option>B</option><option>C</option><option>D</option></select></label>
<label><input type="checkbox" id="passonly"> 합격만</label>
<span class="note">합격: 계열/성립 통과 · 낯섦 ≥4 · DB 표면겹침 ≤2 (숨은 조건은 어울림 ≥4 · 금지 논리겹침 없음 추가)</span>
</header><main id="m"></main>
<script>
const D=__DATA__;const $=id=>document.getElementById(id);const esc=s=>String(s??'').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
const MN={A:'A 기본',B:'B 전체참조',C:'C 반복',D:'D 발산-수렴'};const MN2={A:'A 자유정의',B:'B 메뉴선택',C:'C 베이스유지'};
let tab='bundle';D.bases.forEach((b,i)=>{const o=document.createElement('option');o.value=i;o.textContent=b.id;$('base').appendChild(o)});
function chain(c){if(!c||!c.length)return '';return `<div class="chain">${c.map(s=>`<span class="s">${esc(s)}</span>`).join('<span class="a">→</span>')}</div>`}
function dbref(k){const x=D.DBI[k];return x?`<span class="ref" title="${esc(x.o)}  ⟹  ${esc(x.i)}">${esc(k)}</span> <span class="note">${esc(x.o).slice(0,90)}</span>`:esc(k||'')}
function f(lbl,v){if(v===undefined||v===null||v===''||(Array.isArray(v)&&!v.length))return '';return `<span class="lbl">${lbl}</span>${Array.isArray(v)?esc(v.join(', ')):esc(typeof v==='object'?JSON.stringify(v):v)}`}
function cls(ok){return ok?'good':'bad'}
function pass1(s){return s&&s.계열유지&&s.타당성&&s.낯섦>=4&&s.표면겹침_DB<=2}
function pass3(s){return s&&s.성립가능성&&!s.논리겹침_금지&&s.낯섦>=4&&s.표면겹침_DB<=2&&s.어울림>=4}
function dcard(p){const c=p.cand,s=p.score;return `<div class="card ${pass1(s)?'pass':''}"><span class="m m${p.method}">${MN[p.method]}</span> <b>${esc(p.eid||'')}</b>
 ${s?`<div class="sc"><span class="${cls(s.낯섦>=4)}">낯섦 ${s.낯섦}</span><span class="${cls(s.표면겹침_DB<=2)}">DB 표면겹침 ${s.표면겹침_DB}</span><span class="${cls(s.표면겹침_베이스<=2)}">베이스 표면겹침 ${s.표면겹침_베이스}</span><span>생각요구 ${s.생각요구}</span><span class="${cls(s.계열유지)}">계열 ${s.계열유지?'O':'X'}</span><span class="${cls(s.타당성)}">타당 ${s.타당성?'O':'X'}</span></div>
 <div class="note">💬 ${esc(s.한줄평)}${s.문제점?'<br>⚠ '+esc(s.문제점):''}</div><span class="lbl">가장 가까운 기출</span>${dbref(s.가까운_기출)}`:''}
 <span class="lbl">원문</span><div>${esc(c.원문)}</div>${f('해석된 꼴',c.해석된꼴)}<span class="lbl">사슬</span>${chain(c.사슬)}
 ${f('렌즈',c.렌즈)}${f('노출 성질',c.노출성질)}${f('요구 미지 대상',c.요구_미지대상)}${f('생각 요구 지점',c.생각_요구_지점)}${f('낯선 지점 (생성자 주장)',c.낯선_지점)}</div>`}
function hcard(p){const c=p.cand,s=p.score;return `<div class="card ${pass3(s)?'pass':''}"><span class="m m${p.method}">${MN[p.method]}</span> <b>${esc(p.eid||'')}</b>
 ${s?`<div class="sc"><span class="${cls(s.낯섦>=4)}">낯섦 ${s.낯섦}</span><span class="${cls(s.표면겹침_DB<=2)}">DB 표면겹침 ${s.표면겹침_DB}</span><span class="${cls(s.표면겹침_금지<=2)}">금지 표면겹침 ${s.표면겹침_금지}</span><span class="${cls(!s.논리겹침_금지)}">금지 논리겹침 ${s.논리겹침_금지?'있음':'없음'}</span><span class="${cls(s.어울림>=4)}">어울림 ${s.어울림}</span><span>생각요구 ${s.생각요구}</span><span class="${cls(s.성립가능성)}">성립 ${s.성립가능성?'O':'X'}</span></div>
 <div class="note">💬 ${esc(s.한줄평)}${s.문제점?'<br>⚠ '+esc(s.문제점):''}</div><span class="lbl">가장 가까운 기출</span>${dbref(s.가까운_기출)}`:''}
 <span class="lbl">원문</span><div>${esc(c.원문)}</div>${f('해석된 꼴 (종착 꼴)',c.해석된꼴)}<span class="lbl">사슬</span>${chain(c.사슬)}
 ${f('대상',c.대상)}${f('잡는 성질',c.잡는_성질)}${f('결정하는 자유도',c.결정하는_자유도)}${f('여는 분기',c.여는_분기)}${f('낯선 지점 (생성자 주장)',c.낯선_지점)}</div>`}
function unk(u){return (u||[]).map(x=>`<b>${esc(x.기호)}</b>: ${esc(x.주어진정보||x.종류)} (자유도 ${esc(x.자유도)})`).join('<br>')}
function pool1(B){if(B.exp1_eval)return B.exp1_eval.pool;const P=[];Object.entries(B.exp1).forEach(([m,g])=>g.final.forEach((c,i)=>P.push({method:m,cand:c,eid:m+(i+1)})));return P}
function filt(P,pass){const m=$('meth').value;return P.filter(p=>(!m||p.method===m)&&(!$('passonly').checked||pass(p.score)))}
function sortP(P){return P.slice().sort((a,b)=>((b.score?.낯섦||0)-(a.score?.낯섦||0))||((a.score?.표면겹침_DB||9)-(b.score?.표면겹침_DB||9)))}
function summary(P,keys,pass){const ms=[...new Set(P.map(p=>p.method))].sort();if(!P.some(p=>p.score))return '<p class="note">평가 전입니다.</p>';
 return `<table class="sum"><tr><th>방식</th><th>n</th>${keys.map(k=>`<th>${k}</th>`).join('')}<th>합격</th></tr>${ms.map(m=>{const S=P.filter(p=>p.method===m&&p.score).map(p=>p.score);
 return `<tr><td><span class="m m${m}">${MN[m]}</span></td><td>${S.length}</td>${keys.map(k=>`<td>${(S.reduce((a,s)=>a+(+s[k]||0),0)/S.length).toFixed(2)}</td>`).join('')}<td><b>${S.filter(pass).length}</b></td></tr>`}).join('')}</table>`}
function baseHead(B){return `<div class="two"><div class="card"><span class="lbl">베이스 문항 ${esc(B.id)}</span><div class="prob">${esc(B.problem)}</div></div><div class="card"><details><summary>원본 이미지</summary><img class="orig" src="${esc(B.img)}"></details>
 <span class="lbl">베이스 파생 대상</span>${B.base_derived.map(d=>`<div><span class="ref">${esc(d.key)}</span> ${esc(d.원문)}</div>`).join('')}
 <details><summary>베이스와 연결된 기출 파생 대상 ${B.linked_derived.length}개</summary>${B.linked_derived.map(d=>`<div><span class="ref">${esc(d.key)}</span> ${esc(d.원문)}</div>`).join('')}</details>
 <span class="lbl">숨은 조건 금지 목록</span>베이스 + 연결 문항의 숨은 조건 ${B.banned_n}개</div></div>`}
function render(){const B=D.bases[+$('base').value];let h='';
 if(tab==='e1'){const P=pool1(B);h=baseHead(B)+`<h2>실험 1: 파생 대상 생성 방식 비교</h2>`+summary(P,['낯섦','표면겹침_DB','표면겹침_베이스','생각요구'],pass1)+`<div class="grid">${sortP(filt(P,pass1)).map(dcard).join('')}</div>`;
  if(B.exp1.C&&B.exp1.C.log)h+=`<details><summary>C 반복 방식의 라운드별 비평 기록</summary>${B.exp1.C.log.filter(l=>l.reviews).map(l=>`<h3>라운드 ${l.round}</h3>${l.reviews.map(r=>`<div class="card"><b>${esc(r.cid)}</b> 낯섦 ${r.낯섦} · 겹침 ${r.표면겹침} (${esc(r.가까운_기출)}) · ${esc(r.문제점)}<br><span class="note">→ ${esc(r.수정지시)}</span></div>`).join('')}`).join('')}</details>`}
 if(tab==='e2'){h=`<h2>실험 2: 미지 대상 결정 방식 비교</h2>`;const E=B.exp2_eval;if(!Object.keys(B.exp2).length){h+='<p class="note">아직 실행 전입니다.</p>'}else{
  const S={};if(E)E.pool.forEach(p=>S[p.method+'|'+p.res.did]=p.score);const ds=(B.exp2.A||Object.values(B.exp2)[0]).derived;
  if(E)h+=`<table class="sum"><tr><th>방식</th><th>렌즈작동</th><th>자유도적정</th><th>자연스러움</th><th>숨은조건여지</th></tr>${'ABC'.split('').map(m=>{const ss=E.pool.filter(p=>p.method===m&&p.score).map(p=>p.score);return `<tr><td>${MN2[m]}</td>${['렌즈작동','자유도적정','자연스러움','숨은조건여지'].map(k=>`<td>${(ss.reduce((a,s)=>a+s[k],0)/ss.length).toFixed(2)}</td>`).join('')}</tr>`}).join('')}</table>`;
  ds.forEach(d=>{h+=`<h3>파생 대상 ${esc(d.did)}</h3><div class="card"><span class="lbl">원문</span>${esc(d.원문)}${f('해석된 꼴',d.해석된꼴)}${f('요구 미지 대상',d.요구_미지대상)}</div><div class="grid">`+
   'ABC'.split('').filter(m=>B.exp2[m]).map(m=>{const r=B.exp2[m].results.find(x=>x.did===d.did)||{};const s=S[m+'|'+d.did];
    return `<div class="card"><span class="m m${m}">${MN2[m]}</span>${s?`<div class="sc"><span>렌즈 ${s.렌즈작동}</span><span>자유도 ${s.자유도적정}</span><span>자연 ${s.자연스러움}</span><span>여지 ${s.숨은조건여지}</span></div>${s.문제점?`<div class="note">⚠ ${esc(s.문제점)}</div>`:''}`:''}
    <span class="lbl">미지 대상 (자유도 합 ${esc(r.자유도_합)})</span>${unk(r.미지대상)}${f('파생 대상 재정의',r.파생대상_재정의)}${f('렌즈 작동',r.렌즈_작동)}${f('숨은 조건 여지',r.숨은조건_여지)}${f('선택 이유',r.선택_이유)}</div>`}).join('')+'</div>'})}}
 if(tab==='e3'){h=`<h2>실험 3: 숨은 조건 생성 방식 비교</h2>`;if(!B.exp3.length)h+='<p class="note">아직 실행 전입니다.</p>';
  B.exp3.forEach((E,ci)=>{const c=E.combo;let P=E.eval?E.eval.pool:[];if(!P.length)Object.entries(E.gen).forEach(([m,g])=>g.final.forEach((x,i)=>P.push({method:m,cand:x,eid:m+(i+1)})));
   h+=`<h3>조합 ${ci+1}</h3><div class="card bundle"><span class="lbl">미지 대상</span>${unk(c.미지대상)}<span class="lbl">파생 대상</span>${esc(c.파생대상.원문)}${f('해석된 꼴',c.파생대상.해석된꼴)}</div>`+summary(P,['낯섦','표면겹침_DB','표면겹침_금지','어울림','생각요구'],pass3)+`<div class="grid">${sortP(filt(P,pass3)).map(hcard).join('')}</div>`})}
 if(tab==='bundle'){h=baseHead(B)+`<h2>최종 조합: 미지 대상 + 파생 대상 + 숨은 조건</h2><p class="note">실험 3의 조합마다 합격한 숨은 조건을 붙인 묶음입니다. 각 묶음이 드래프트 스키마 인스턴스의 앞부분이 됩니다.</p>`;
  if(!B.exp3.length)h+='<p class="note">실험 3 실행 전입니다.</p>';
  B.exp3.forEach((E,ci)=>{const c=E.combo;const P=(E.eval?E.eval.pool:[]).filter(p=>pass3(p.score));const top=sortP(P);
   h+=`<div class="card bundle"><h3>조합 ${ci+1}</h3><div class="two"><div><span class="lbl">미지 대상 (자유도 합 ${esc(c.자유도_합)})</span>${unk(c.미지대상)}<span class="lbl">파생 대상</span>${esc(c.파생대상.원문)}${f('해석된 꼴',c.파생대상.해석된꼴)}<span class="lbl">사슬</span>${chain(c.파생대상.사슬)}${f('렌즈 작동',c.렌즈_작동)}</div>
   <div><span class="lbl">합격한 숨은 조건 ${top.length}개</span>${top.map(p=>`<div class="card"><span class="m m${p.method}">${MN[p.method]}</span> 낯섦 ${p.score.낯섦} · 어울림 ${p.score.어울림} · DB겹침 ${p.score.표면겹침_DB}<div>${esc(p.cand.원문)}</div>${f('해석된 꼴',p.cand.해석된꼴)}${f('여는 분기',p.cand.여는_분기)}</div>`).join('')||'<p class="note">합격한 조건 없음 (실험 3 탭에서 전체 후보를 보세요)</p>'}</div></div></div>`})}
 $('m').innerHTML=h;renderMathInElement($('m'),{delimiters:[{left:'$$',right:'$$',display:true},{left:'$',right:'$',display:false},{left:'\\(',right:'\\)',display:false}],throwOnError:false})}
document.querySelectorAll('#tab button').forEach(b=>b.onclick=()=>{tab=b.dataset.t;document.querySelectorAll('#tab button').forEach(x=>x.classList.toggle('on',x===b));render()});
['base','meth','passonly'].forEach(id=>$(id).onchange=render);
document.querySelector('#tab button').classList.add('on');render();
</script></body></html>"""

if __name__ == "__main__":
    main()
