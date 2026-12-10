"""혼합 방식 판정 결과(similarity/hybrid/judgments.jsonl)를 항목별 이웃 뷰어로 렌더링.
사용: python3 tools/render/build_neighbors_viewer.py
출력: data/processed/killer/schema_v03/similarity_neighbors.html
"""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
SD = ROOT / "data/processed/killer/schema_v03"; SIM = SD / "similarity"


def main():
    items = {json.loads(l)["key"]: json.loads(l) for l in open(SIM / "items.jsonl")}
    summ = {json.loads(l)["key"]: json.loads(l) for l in open(SIM / "hybrid/summaries.jsonl")}
    gold = {"|".join(sorted((g["X"], g["Y"]))): g["gold"] for g in map(json.loads, open(SIM / "gold_pairs.jsonl")) if g["gold"] != "R"}
    J = [json.loads(l) for l in open(SIM / "hybrid/judgments.jsonl")]

    I = {}
    for k, it in items.items():
        s = summ.get(k, {})
        I[k] = {"k": k, "pid": it["pid"], "kind": it["종류"], "원문": it["원문"], "해석": it["해석된꼴"], "사슬": it["사슬"],
                "연결": it["연결"], "라벨": s.get("라벨", ""), "성질": s.get("성질", []), "요약": s.get("요약", "")}
    E = []
    for o in J:
        E.append({"a": o["X"], "b": o["Y"], "s": o["유사"], "c": o["확신"], "x": o["교차적합"], "sh": o.get("공유_논리", ""),
                  "d": o.get("차이", ""), "r": o.get("근거", ""), "g": gold.get("|".join(sorted((o["X"], o["Y"]))), "")})
    data = json.dumps({"I": I, "E": E}, ensure_ascii=False).replace("</", "<\\/")
    (SD / "similarity_neighbors.html").write_text(TEMPLATE.replace("__DATA__", data), encoding="utf-8")
    print("wrote", SD / "similarity_neighbors.html", len(I), "items", len(E), "judged pairs", sum(e["s"] for e in E), "similar")

TEMPLATE = r"""<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>논리 유사 이웃 (혼합 판정)</title>
<link rel="stylesheet" href="assets/katex/katex.min.css"><script src="assets/katex/katex.min.js"></script><script src="assets/katex/auto-render.min.js"></script>
<style>
body{margin:0;font-family:-apple-system,"Apple SD Gothic Neo","Noto Sans KR",sans-serif;font-size:14px;line-height:1.55;color:#1d2330;background:#f6f7f9;display:flex;height:100vh}
#side{width:330px;border-right:1px solid #e5e7eb;background:#fff;display:flex;flex-direction:column}
#ctl{padding:10px;border-bottom:1px solid #e5e7eb;display:flex;flex-direction:column;gap:6px}
#ctl input,#ctl select{font:inherit;padding:4px 6px;border:1px solid #d1d5db;border-radius:6px}
#ctl label{font-size:12px;color:#4b5563}
#list{overflow:auto;flex:1}
.li{padding:7px 10px;border-bottom:1px solid #f1f2f4;cursor:pointer}.li:hover{background:#f8fafc}.li.on{background:#eef2ff}
.li .t{font-size:12px;color:#6b7280}.li .lb{font-weight:600}.deg{float:right;background:#e5e7eb;border-radius:999px;padding:0 7px;font-size:12px}
#main{flex:1;overflow:auto;padding:18px 24px}
.card{background:#fff;border:1px solid #e5e7eb;border-radius:10px;padding:12px 14px;margin-bottom:12px}
.lbl{display:block;color:#6b7280;font-size:11px;font-weight:600}
.chip{display:inline-block;background:#f1f5f9;border-radius:999px;padding:0 8px;margin:1px 2px;font-size:12px}
.chain{display:flex;flex-wrap:wrap;gap:4px;align-items:center}.chain .s{background:#fafafa;border:1px solid #e5e7eb;border-radius:6px;padding:1px 6px}.chain .a{color:#9ca3af}
.nb{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.nb .card{margin:0}.sim{border-left:4px solid #059669}.non{border-left:4px solid #d1d5db}
.tag{font-size:11px;border-radius:5px;padding:0 6px;margin-left:4px;color:#fff}.hi{background:#059669}.mid{background:#d97706}.lo{background:#9ca3af}
.gx{background:#2563eb}.gc{background:#dc2626}
.x{font-size:11px;color:#374151;background:#f3f4f6;border-radius:5px;padding:0 6px;margin-left:4px}
h2{font-size:16px;margin:0 0 8px}h3{font-size:14px;margin:18px 0 8px}
a.go{color:#2f5bd3;cursor:pointer;text-decoration:none;font-weight:600}
.stat{font-size:12px;color:#6b7280}
</style></head><body>
<div id="side"><div id="ctl">
<input id="q" placeholder="검색 (id, 라벨, 원문, 요약)">
<div><label>종류 </label><select id="kind"><option value="">전체</option><option>파생 대상</option><option>숨은 조건</option></select>
<label> 확신 ≥ </label><select id="conf"><option value="0">낮음</option><option value="1">중간</option><option value="2">높음</option></select></div>
<div><label><input type="checkbox" id="xonly"> 교차 적합 양방향만 (진정 유사)</label></div>
<div><label><input type="checkbox" id="shownon"> 비유사 판정 후보도 보기</label></div>
<div class="stat" id="stat"></div></div><div id="list"></div></div>
<div id="main"></div>
<script>
const D=__DATA__;const esc=s=>String(s??'').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
const CR={'낮음':0,'중간':1,'높음':2};let cur=null;
const $=id=>document.getElementById(id);
function ok(e){return e.s&&CR[e.c]>=+$('conf').value&&(!$('xonly').checked||e.x==='양방향')}
function nbrs(k){return D.E.filter(e=>e.a===k||e.b===k).map(e=>({...e,o:e.a===k?e.b:e.a}))}
function chain(c){if(!c||!c.length)return '<span class="stat">없음</span>';return `<div class="chain">${c.map(s=>`<span class="s">${esc(s)}</span>`).join('<span class="a">→</span>')}</div>`}
function itemHTML(it,full){return `<div><b>${esc(it.k)}</b> <span class="chip">${esc(it.kind)}</span></div>
 <div style="margin:4px 0"><span class="lbl">논리 요약</span><b>${esc(it.라벨)}</b> ${it.성질.map(p=>`<span class="chip">${esc(p)}</span>`).join('')}<div>${esc(it.요약)}</div></div>
 <div><span class="lbl">원문</span>${esc(it.원문)}</div><div><span class="lbl">해석된 꼴</span>${esc(it.해석)}</div>
 ${full?`<div><span class="lbl">사슬</span>${chain(it.사슬)}</div>${it.연결.length?`<div><span class="lbl">연결</span>${it.연결.map(esc).join('<br>')}</div>`:''}<details><summary class="stat">원본 문항 이미지</summary><img loading="lazy" style="max-width:100%" src="../problems/${esc(it.pid)}/original.png"></details>`:''}`}
function list(){
 const q=$('q').value.trim(),kd=$('kind').value;
 const deg={};D.E.forEach(e=>{if(ok(e)){deg[e.a]=(deg[e.a]||0)+1;deg[e.b]=(deg[e.b]||0)+1}});
 const L=Object.values(D.I).filter(it=>(!kd||it.kind===kd)&&(!q||JSON.stringify(it).includes(q)));
 L.sort((a,b)=>(deg[b.k]||0)-(deg[a.k]||0));
 const ne=D.E.filter(ok).length;$('stat').textContent=`항목 ${L.length} · 현재 기준 유사 쌍 ${ne} / 판정 ${D.E.length}`;
 $('list').innerHTML=L.map(it=>`<div class="li ${it.k===cur?'on':''}" data-k="${esc(it.k)}"><span class="deg">${deg[it.k]||0}</span><div class="lb">${esc(it.라벨)}</div><div class="t">${esc(it.k)}</div></div>`).join('');
 document.querySelectorAll('.li').forEach(d=>d.onclick=()=>{cur=d.dataset.k;list();show()});
}
function show(){
 if(!cur){$('main').innerHTML='<p class="stat">왼쪽에서 항목을 고르세요. 숫자는 현재 기준을 통과한 유사 이웃 수입니다.</p>';return}
 const it=D.I[cur];const N=nbrs(cur);const S=N.filter(ok).sort((a,b)=>CR[b.c]-CR[a.c]);const R=$('shownon').checked?N.filter(e=>!ok(e)):[];
 const nb=e=>`<div class="card ${ok(e)?'sim':'non'}"><div><a class="go" data-k="${esc(e.o)}">${esc(e.o)}</a>
  <span class="tag ${e.s?(e.c==='높음'?'hi':e.c==='중간'?'mid':'lo'):'lo'}">${e.s?'유사':'비유사'} · ${esc(e.c)}</span><span class="x">교차 ${esc(e.x)}</span>
  ${e.g?`<span class="tag ${e.g==='C'?'gc':'gx'}">정답 ${e.g}</span>`:''}</div>
  ${e.sh?`<div><span class="lbl">공유 논리</span>${esc(e.sh)}</div>`:''}${e.d?`<div><span class="lbl">차이</span>${esc(e.d)}</div>`:''}<div><span class="lbl">근거</span>${esc(e.r)}</div>
  <hr style="border:none;border-top:1px solid #f1f2f4">${itemHTML(D.I[e.o],false)}</div>`;
 $('main').innerHTML=`<div class="card">${itemHTML(it,true)}</div><h3>유사 이웃 ${S.length}</h3><div class="nb">${S.map(nb).join('')||'<p class="stat">없음</p>'}</div>
  ${R.length?`<h3>후보였지만 비유사 / 기준 미달 ${R.length}</h3><div class="nb">${R.map(nb).join('')}</div>`:''}`;
 document.querySelectorAll('a.go').forEach(a=>a.onclick=()=>{cur=a.dataset.k;list();show();$('main').scrollTop=0});
 renderMathInElement($('main'),{delimiters:[{left:'$$',right:'$$',display:true},{left:'$',right:'$',display:false}],throwOnError:false});
}
['q','kind','conf','xonly','shownon'].forEach(id=>$(id).oninput=()=>{list();show()});
list();show();
</script></body></html>"""


if __name__ == "__main__":
    main()
