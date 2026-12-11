"""생성 방식별 '과정' 뷰어: 방식마다 어떤 입력·단계·중간 산출물을 거쳐 파생 대상/숨은 조건을 만들었는지.
- 실험1(파생 대상), 실험3(숨은 조건) × 방식 A/B/C/D
- A·B: 한 번 호출 → 후보 / C: 라운드별 후보 + 비평 + 수정 / D: 아이디어 → 선택 → 상세화
- 실제로 쓴 프롬프트 템플릿 포함
사용: python3 tools/render/build_process_viewer.py
출력: data/processed/killer/gen_exp/process_viewer.html
"""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
G = ROOT / "data/processed/killer/gen_exp"
sys.path.insert(0, str(ROOT / "tools/gen"))
import exp1_derived as E1, exp3_hidden as E3
from common import NOVELTY, DERIVED_DEF

L = lambda n: json.loads((G / n).read_text()) if (G / n).exists() else None


def main():
    data = {"e1": [], "e3": [], "prompts": {
        "e1": {"공통: 낯섦 정의": NOVELTY, "공통: 파생 대상 정의": DERIVED_DEF, "후보 형식": E1.CAND_FMT,
               "A·B 생성 (B는 낯섦 정의 + 기출 전체 포함)": E1.gen_prompt.__doc__ or "아래 'A·B 생성 예시' 참고",
               "C 비평": E1.CRITIC, "C 수정": E1.REVISE, "D 발산": E1.IDEAS, "D 선택": E1.SELECT, "D 상세화": E1.ELAB, "블라인드 평가": E1.EVAL},
        "e3": {"숨은 조건 정의": E3.HID_DEF, "후보 형식": E3.CAND_FMT, "A·B 생성": E3.GEN, "C 비평": E3.CRITIC, "C 수정": E3.REVISE,
               "D 발산": E3.IDEAS, "D 선택": E3.SELECT, "D 상세화": E3.ELAB, "블라인드 평가": E3.EVAL}}}
    # A·B 생성 프롬프트는 함수로 만들어지므로 실제 예시(베이스 1개)를 앞부분만 보여 준다
    bp = E1.base_pack(E1.BASES[0])
    data["prompts"]["e1"]["A·B 생성 예시 (B, 레퍼런스 목록은 생략)"] = E1.gen_prompt(bp, True).split("### 미적분I 킬러 기출의 파생 대상 전체")[0] + "\n### 미적분I 킬러 기출의 파생 대상 전체 ... (102개 목록 생략)\n\n## 과제" + E1.gen_prompt(bp, True).split("## 과제")[1]
    del data["prompts"]["e1"]["A·B 생성 (B는 낯섦 정의 + 기출 전체 포함)"]

    for b in E1.BASES:
        ev = L(f"exp1_eval_{b}.json")
        sc = {}
        if ev:
            for p in ev["pool"]: sc[(p["method"], p["idx"])] = p["score"]
        M = {}
        for m in "ABCD":
            g = L(f"exp1_gen_{b}_{m}.json")
            if not g: continue
            M[m] = {"final": g["final"], "log": g.get("log"), "cost": g.get("cost"),
                    "scores": [sc.get((m, i)) for i in range(len(g["final"]))]}
        bpk = E1.base_pack(b)
        data["e1"].append({"base": b, "problem": bpk["problem"], "base_derived": [d["원문"] for d in bpk["base_derived"]],
                           "n_linked": len(bpk["linked_derived"]), "M": M})
    for b in E1.BASES:
        for ci, combo in enumerate(L(f"exp3_combos_{b}.json") or []):
            ev = L(f"exp3_eval_{b}_c{ci}.json"); sc = {}
            if ev:
                for p in ev["pool"]: sc[(p["method"], p["idx"])] = p["score"]
            M = {}
            for m in "ABCD":
                g = L(f"exp3_gen_{b}_c{ci}_{m}.json")
                if not g: continue
                M[m] = {"final": g["final"], "log": g.get("log"), "cost": g.get("cost"),
                        "scores": [sc.get((m, i)) for i in range(len(g["final"]))]}
            data["e3"].append({"base": b, "ci": ci, "combo": combo, "n_banned": len(E1.base_pack(b)["banned_hidden"]), "M": M})
    s = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    (G / "process_viewer.html").write_text(TEMPLATE.replace("__DATA__", s), encoding="utf-8")
    print("wrote", G / "process_viewer.html")


TEMPLATE = r"""<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>생성 방식별 과정</title>
<link rel="stylesheet" href="../schema_v03/assets/katex/katex.min.css"><script src="../schema_v03/assets/katex/katex.min.js"></script><script src="../schema_v03/assets/katex/auto-render.min.js"></script>
<style>
:root{--line:#e5e7eb;--mute:#6b7280;--acc:#2f5bd3}
*{box-sizing:border-box}body{margin:0;font-family:-apple-system,"Apple SD Gothic Neo","Noto Sans KR",sans-serif;font-size:14px;line-height:1.6;color:#1d2330;background:#f6f7f9}
header{position:sticky;top:0;z-index:5;background:#fff;border-bottom:1px solid var(--line);padding:10px 20px;display:flex;gap:14px;align-items:center;flex-wrap:wrap}
header h1{font-size:17px;margin:0}.seg{display:inline-flex;border:1px solid #cbd5e1;border-radius:8px;overflow:hidden}.seg button{border:none;background:#fff;padding:5px 12px;font:inherit;cursor:pointer}.seg button.on{background:#1d2330;color:#fff}
header select{font:inherit;padding:3px 6px;border:1px solid #d1d5db;border-radius:6px;max-width:420px}
main{padding:16px 24px 80px;max-width:1500px}
h2{font-size:17px;margin:24px 0 10px;padding-bottom:4px;border-bottom:2px solid var(--line)}h3{font-size:15px;margin:16px 0 8px}
.card{background:#fff;border:1px solid var(--line);border-radius:10px;padding:12px 14px;margin:10px 0}
.flow{display:flex;flex-wrap:wrap;align-items:stretch;gap:6px;margin:8px 0}
.step{background:#eef2ff;border:1px solid #c7d2fe;border-radius:8px;padding:6px 10px;max-width:260px;font-size:13px}.step b{display:block;font-size:12px;color:#3730a3}
.arr{align-self:center;color:#9ca3af;font-size:18px}
.loop{border:2px dashed #a78bfa;border-radius:10px;padding:6px;display:flex;gap:6px;align-items:stretch}.loop .tag{align-self:center;color:#7c3aed;font-weight:700;font-size:12px}
.m{display:inline-block;font-weight:800;color:#fff;border-radius:6px;padding:0 8px;font-size:12px}.mA{background:#64748b}.mB{background:#2563eb}.mC{background:#7c3aed}.mD{background:#db2777}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(420px,1fr));gap:10px}
.lbl{display:block;color:var(--mute);font-size:11px;font-weight:700;margin-top:5px}
.sc{display:flex;flex-wrap:wrap;gap:4px;margin:4px 0}.sc span{font-size:12px;border-radius:5px;padding:0 6px;background:#f1f5f9}
.good{background:#dcfce7!important;color:#166534}.bad{background:#fee2e2!important;color:#991b1b}.pass{border:2px solid #16a34a}
.chain{display:flex;flex-wrap:wrap;gap:4px;align-items:center}.chain .s{background:#fafafa;border:1px solid var(--line);border-radius:6px;padding:1px 6px}.chain .a{color:#9ca3af}
.round{border-left:4px solid #a78bfa;padding-left:12px;margin:14px 0}
.chg{font-size:11px;border-radius:5px;padding:0 6px;margin-left:4px}.keep{background:#e0f2fe;color:#075985}.mod{background:#fef3c7;color:#92400e}.new{background:#fce7f3;color:#9d174d}
.rev{background:#faf5ff;border:1px solid #e9d5ff;border-radius:8px;padding:6px 8px;margin-top:6px;font-size:13px}
.idea{padding:5px 8px;border:1px solid var(--line);border-radius:6px;background:#fff;margin:4px 0;font-size:13px}.idea.sel{border:2px solid #db2777;background:#fdf2f8}
pre{white-space:pre-wrap;background:#0f172a;color:#e2e8f0;padding:10px;border-radius:8px;font-size:12px;max-height:520px;overflow:auto}
details summary{cursor:pointer;color:var(--acc)}table.sum{border-collapse:collapse;background:#fff}table.sum td,table.sum th{border:1px solid var(--line);padding:4px 10px;text-align:center}table.sum th{background:#f8fafc}
.note{color:var(--mute);font-size:13px}.prob{white-space:pre-wrap}
</style></head><body>
<header><h1>생성 방식별 과정</h1>
<span class="seg" id="exp"><button data-e="e1">파생 대상 (실험1)</button><button data-e="e3">숨은 조건 (실험3)</button></span>
<select id="ctx"></select>
<span class="seg" id="meth"><button data-m="A">A 기본</button><button data-m="B">B 전체참조</button><button data-m="C">C 반복</button><button data-m="D">D 발산-수렴</button></span>
</header><main id="m"></main>
<script>
const D=__DATA__;const $=id=>document.getElementById(id);const esc=s=>String(s??'').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
let ex='e1',mt='C';
const DESC={
 e1:{A:{one:'베이스 문항과, 베이스에 논리적으로 연결된 기출 파생 대상만 보여 주고 한 번에 6개를 만들게 한다.',calls:'LLM 1회',
     flow:[['입력','베이스 문항 + 스키마 + 베이스 파생 대상 + 연결된 기출 파생 대상'],['생성 1회','계열은 유지하고 표면은 겹치지 않는 후보 6개']]},
    B:{one:'A에 더해 낯섦의 정의(척도 1~5)와 미적분I 킬러 기출 파생 대상 전체 102개를 보여 주고, 낯섦 4~5를 목표로 한 번에 6개를 만들게 한다.',calls:'LLM 1회',
     flow:[['입력','A 입력 + 낯섦 정의 + 기출 파생 대상 전체 102개'],['생성 1회','낯섦 4~5를 목표로 후보 6개']]},
    C:{one:'B로 시작한 뒤, 비평 에이전트가 후보마다 표면 겹침·낯섦·생각요구·계열·타당성을 채점하고 수정 지시를 쓴다. 생성 에이전트가 그 지시대로 고친다. 좋은 후보는 유지하고 가장 약한 2개는 새 방향으로 교체하는 것을 3라운드 반복한다.',calls:'LLM 7회 (생성 1 + (비평+수정)×3)',
     flow:[['라운드 0','B와 같은 생성 → 6개'],['LOOP','비평: 후보별 점수 + 가장 가까운 기출 + 수정 지시','수정: 유지 / 수정 / 약한 2개 교체'],['최종','라운드 3의 6개']]},
    D:{one:'먼저 짧은 아이디어 20개를 최대한 다른 방향으로 발산시킨다. 별도 호출에서 가장 낯설고 타당한 6개를 고르고, 마지막 호출에서 그 6개를 상세한 스키마 인스턴스로 다듬는다.',calls:'LLM 3회',
     flow:[['발산','한 줄 아이디어 20개 (장치 + 해석)'],['선택','낯섦·표면·타당성으로 6개 선택 + 이유'],['상세화','6개를 원문·해석·사슬·렌즈… 형식으로']]}},
 e3:{A:{one:'정해진 미지 대상과 파생 대상, 그리고 금지 목록(베이스 문항과 연결 문항의 숨은 조건)만 보여 주고 한 번에 6개를 만들게 한다.',calls:'LLM 1회',
     flow:[['입력','미지 대상 + 파생 대상 + 베이스 문항 + 금지 목록'],['생성 1회','파생 대상과 어울리고 금지 목록과 다른 조건 6개']]},
    B:{one:'A에 더해 낯섦의 정의와 미적분I 킬러 기출 숨은 조건 전체 108개를 보여 주고, "굉장히 새롭게 보이는" 조건을 한 번에 6개 만들게 한다.',calls:'LLM 1회',
     flow:[['입력','A 입력 + 낯섦 정의 + 기출 숨은 조건 전체 108개'],['생성 1회','낯섦 4~5를 목표로 조건 6개']]},
    C:{one:'B로 시작한 뒤, 비평 에이전트가 표면 겹침(DB·금지)·낯섦·어울림·성립 가능성을 채점하고 수정 지시를 쓴다. 생성 에이전트가 고치는 것을 3라운드 반복한다.',calls:'LLM 7회',
     flow:[['라운드 0','B와 같은 생성 → 6개'],['LOOP','비평: 점수 + 가장 가까운 기출 + 수정 지시','수정: 유지 / 수정 / 약한 2개 교체'],['최종','라운드 3의 6개']]},
    D:{one:'조건 아이디어 20개를 위장 언어·잡는 성질·형식을 섞어 발산시킨다. 6개를 고른 뒤 상세화한다.',calls:'LLM 3회',
     flow:[['발산','한 줄 조건 아이디어 20개 (조건 + 강제하는 사실)'],['선택','낯섦·표면·금지·어울림으로 6개'],['상세화','원문·해석된 꼴·사슬·여는 분기… 형식으로']]}}};
function flow(f){return `<div class="flow">${f.map((s,i)=>{const box=s[0]==='LOOP'?`<div class="loop"><span class="tag">×3 라운드</span>${s.slice(1).map((t,j)=>`<div class="step"><b>${j?'수정':'비평'}</b>${esc(t)}</div>`).join('<span class="arr">→</span>')}</div>`:`<div class="step"><b>${esc(s[0])}</b>${esc(s[1])}</div>`;return (i?'<span class="arr">→</span>':'')+box}).join('')}</div>`}
function chain(c){if(!c||!c.length)return '';return `<div class="chain">${c.map(s=>`<span class="s">${esc(s)}</span>`).join('<span class="a">→</span>')}</div>`}
function f(l,v){if(v==null||v===''||(Array.isArray(v)&&!v.length))return '';return `<span class="lbl">${l}</span>${Array.isArray(v)?esc(v.join(', ')):esc(typeof v==='object'?JSON.stringify(v):v)}`}
const cl=b=>b?'good':'bad';
function pass(s){if(!s)return false;return ex==='e1'?(s.계열유지&&s.타당성&&s.낯섦>=4&&s.표면겹침_DB<=2):(s.성립가능성&&!s.논리겹침_금지&&s.낯섦>=4&&s.표면겹침_DB<=2&&s.어울림>=4)}
function scoreRow(s){if(!s)return '';const base=ex==='e1'?`<span class="${cl(s.표면겹침_베이스<=2)}">베이스겹침 ${s.표면겹침_베이스}</span><span>생각 ${s.생각요구}</span><span class="${cl(s.계열유지)}">계열 ${s.계열유지?'O':'X'}</span><span class="${cl(s.타당성)}">타당 ${s.타당성?'O':'X'}</span>`:
 `<span class="${cl(s.표면겹침_금지<=2)}">금지겹침 ${s.표면겹침_금지}</span><span class="${cl(!s.논리겹침_금지)}">금지논리 ${s.논리겹침_금지?'겹침':'없음'}</span><span class="${cl(s.어울림>=4)}">어울림 ${s.어울림}</span><span>생각 ${s.생각요구}</span><span class="${cl(s.성립가능성)}">성립 ${s.성립가능성?'O':'X'}</span>`;
 return `<div class="sc"><b style="font-size:12px">블라인드 평가</b><span class="${cl(s.낯섦>=4)}">낯섦 ${s.낯섦}</span><span class="${cl(s.표면겹침_DB<=2)}">DB겹침 ${s.표면겹침_DB}</span>${base}</div><div class="note">💬 ${esc(s.한줄평)}${s.문제점?' · ⚠ '+esc(s.문제점):''}</div>`}
function cand(c,extra){return `<span class="lbl">원문</span><div>${esc(c.원문)}</div>${f('해석된 꼴',c.해석된꼴)}<span class="lbl">사슬</span>${chain(c.사슬)}
 ${ex==='e1'?f('렌즈',c.렌즈)+f('노출 성질',c.노출성질)+f('요구 미지 대상',c.요구_미지대상):f('잡는 성질',c.잡는_성질)+f('결정하는 자유도',c.결정하는_자유도)+f('여는 분기',c.여는_분기)}${f('낯선 지점 (생성자 주장)',c.낯선_지점)}${extra||''}`}
function review(r){if(!r)return '';const k=ex==='e1'?`겹침 ${r.표면겹침}`:`DB겹침 ${r.표면겹침_DB} · 금지겹침 ${r.금지겹침} · 어울림 ${r.어울림}`;
 return `<div class="rev"><b>비평</b> 낯섦 ${r.낯섦} · ${k}${r.생각요구?` · 생각 ${r.생각요구}`:''} · 가까운 기출 ${esc(r.가까운_기출)}${r.문제점?`<br><span class="lbl">문제점</span>${esc(r.문제점)}`:''}<span class="lbl">수정 지시</span>${esc(r.수정지시)}</div>`}
function ctxList(){return ex==='e1'?D.e1.map((x,i)=>[i,`베이스 ${x.base}`]):D.e3.map((x,i)=>[i,`${x.base} · 조합 ${x.ci+1}: ${x.combo.파생대상.원문.replace(/\$/g,'').slice(0,60)}…`])}
function fillCtx(){const v=$('ctx').value;$('ctx').innerHTML=ctxList().map(([i,t])=>`<option value="${i}">${esc(t)}</option>`).join('');if(v&&$('ctx').options[v])$('ctx').value=v}
function summary(X){return `<table class="sum"><tr><th>방식</th><th>LLM 호출</th><th>사용량(USD 환산)</th><th>평균 낯섦</th><th>평균 DB겹침</th><th>합격</th></tr>${'ABCD'.split('').filter(m=>X.M[m]).map(m=>{const S=X.M[m].scores.filter(Boolean);const a=k=>(S.reduce((x,s)=>x+s[k],0)/S.length).toFixed(2);
 return `<tr><td><span class="m m${m}">${m}</span></td><td>${DESC[ex][m].calls}</td><td>$${(+X.M[m].cost||0).toFixed(2)}</td><td>${S.length?a('낯섦'):'-'}</td><td>${S.length?a('표면겹침_DB'):'-'}</td><td><b>${S.filter(pass).length}/${X.M[m].final.length}</b></td></tr>`}).join('')}</table>`}
function render(){const X=D[ex][+$('ctx').value||0];const G=X.M[mt];let h='';
 h+=ex==='e1'?`<div class="card"><span class="lbl">베이스 ${esc(X.base)}</span><div class="prob">${esc(X.problem)}</div><span class="lbl">베이스 파생 대상</span>${X.base_derived.map(esc).join('<br>')}<div class="note">연결된 기출 파생 대상 ${X.n_linked}개, 기출 파생 대상 전체 102개를 레퍼런스로 사용</div></div>`
 :`<div class="card"><span class="lbl">고정된 입력 (실험 1·2에서 고른 조합)</span><b>미지 대상</b>: ${X.combo.미지대상.map(u=>`${esc(u.기호)} — ${esc(u.주어진정보)} (자유도 ${esc(u.자유도)})`).join(' / ')}<br><b>파생 대상</b>: ${esc(X.combo.파생대상.원문)}${f('해석된 꼴',X.combo.파생대상.해석된꼴)}<div class="note">금지 목록: 베이스 ${esc(X.base)}와 연결 문항의 숨은 조건 ${X.n_banned}개 · 레퍼런스: 기출 숨은 조건 전체 108개 (B·C·D)</div></div>`;
 h+=`<h2>방식 비교</h2>${summary(X)}`;
 const d=DESC[ex][mt];h+=`<h2><span class="m m${mt}">${mt}</span> 이 방식은 어떻게 만들었나</h2><div class="card">${esc(d.one)}${flow(d.flow)}<div class="note">${d.calls}</div></div>`;
 if(!G){$('m').innerHTML=h+'<p class="note">결과 없음</p>';return}
 if(mt==='A'||mt==='B'){h+=`<h2>결과: 한 번의 호출로 나온 6개</h2><div class="grid">${G.final.map((c,i)=>`<div class="card ${pass(G.scores[i])?'pass':''}"><b>${esc(c.cid||i+1)}</b>${scoreRow(G.scores[i])}${cand(c)}</div>`).join('')}</div>`}
 if(mt==='C'){const lg=G.log||[];h+=`<h2>과정: 라운드별 후보 → 비평 → 수정</h2><p class="note">각 라운드 카드의 보라색 상자는 그 후보에 대한 다음 비평이다. 꼬리표는 직전 라운드와 비교한 상태다: 유지(원문 동일), 수정(같은 번호, 원문 변경), 신규(새 번호).</p>`;
  lg.forEach((r,k)=>{const prev=k?Object.fromEntries(lg[k-1].candidates.map(c=>[c.cid,c.원문])):null;const nextRev=lg[k+1]?Object.fromEntries(lg[k+1].reviews.map(v=>[v.cid,v])):{};const fin=k===lg.length-1;
   h+=`<div class="round"><h3>라운드 ${k}${k===0?' (초기 생성)':''}${fin?' · 최종':''}</h3><div class="grid">${r.candidates.map((c,i)=>{const tag=!prev?'':(prev[c.cid]===undefined?'<span class="chg new">신규</span>':prev[c.cid]===c.원문?'<span class="chg keep">유지</span>':'<span class="chg mod">수정</span>');
    return `<div class="card ${fin&&pass(G.scores[i])?'pass':''}"><b>${esc(c.cid)}</b>${tag}${fin?scoreRow(G.scores[i]):''}${cand(c,fin?'':review(nextRev[c.cid]))}</div>`}).join('')}</div></div>`})}
 if(mt==='D'){const lg=(G.log||[])[0]||{};const sel=Object.fromEntries((lg.selected||[]).map(s=>[String(s.iid),s.이유]));
  h+=`<h2>과정 1: 발산 — 아이디어 ${lg.ideas?lg.ideas.length:0}개</h2><p class="note">분홍 테두리는 선택 단계에서 뽑힌 아이디어와 그 이유다.</p>${(lg.ideas||[]).map(i=>`<div class="idea ${sel[String(i.iid)]?'sel':''}"><b>${esc(i.iid)}.</b> ${esc(i.장치||i.조건)} <span class="note">⟹ ${esc(i.해석||i.강제하는_사실)}</span>${sel[String(i.iid)]?`<div class="rev"><b>선택 이유</b> ${esc(sel[String(i.iid)])}</div>`:''}</div>`).join('')}
  <h2>과정 2: 상세화 — 선택된 6개</h2><div class="grid">${G.final.map((c,i)=>`<div class="card ${pass(G.scores[i])?'pass':''}"><b>${esc(c.cid||i+1)}</b>${scoreRow(G.scores[i])}${cand(c)}</div>`).join('')}</div>`}
 const P=D.prompts[ex];h+=`<h2>실제로 쓴 프롬프트</h2><p class="note">{중괄호}는 실행할 때 채워지는 자리다. base·allb·ctx에는 베이스 문항, 레퍼런스 목록, 금지 목록이 들어간다.</p>${Object.entries(P).map(([k,v])=>`<details><summary>${esc(k)}</summary><pre>${esc(v)}</pre></details>`).join('')}`;
 $('m').innerHTML=h;renderMathInElement($('m'),{delimiters:[{left:'$$',right:'$$',display:true},{left:'$',right:'$',display:false}],throwOnError:false,ignoredTags:['pre','script','style','textarea','noscript']})}
function seg(id,attr,set){document.querySelectorAll(`#${id} button`).forEach(b=>b.onclick=()=>{set(b.dataset[attr]);document.querySelectorAll(`#${id} button`).forEach(x=>x.classList.toggle('on',x===b));if(id==='exp')fillCtx();render()})}
seg('exp','e',v=>ex=v);seg('meth','m',v=>mt=v);$('ctx').onchange=render;
document.querySelector('#exp button').classList.add('on');document.querySelector('#meth button[data-m=C]').classList.add('on');fillCtx();render();
</script></body></html>"""

if __name__ == "__main__":
    main()
