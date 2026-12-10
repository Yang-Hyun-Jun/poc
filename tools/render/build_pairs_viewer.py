"""유사도 예시 쌍(docs/similarity_pairs_v0.md)을 실제 추출 데이터와 함께 렌더링한다.

사용: python3 tools/render/build_pairs_viewer.py
출력: data/processed/killer/schema_v03/similarity_pairs.html
"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
SD = ROOT / "data/processed/killer/schema_v03"

PAIRS = [
 # (번호, 구분, 종류, [(문항id, 항목id)], 표면, 해석, 근거)
 ("D-1","A","derived",[("2017-9월-나형-29","D1"),("2023-6월-공통-20","D1")],"이동 구간 적분","둘 다 $g'=(\\text{끝점 값})-(\\text{시작점 값})$","같은 렌즈다. 구간 양 끝의 값 차가 g의 증감을 정하므로 극값 조건이 '두 점에서 같은 높이'로 번역된다."),
 ("D-2","A","derived",[("2021-수능-나형-20","D2"),("2022-6월-공통-20","D1")],"적분 기호 안에 x가 들어간 적분함수","둘 다 $g'=(\\text{인수})\\times(\\text{적분함수})$ 곱 꼴","표면도 논리도 같다. 두 문항 모두 숨은 조건 '오직 하나의 극값'과 결합한다(H-1)."),
 ("D-3","A","derived",[("2023-9월-공통-22","D1"),("2026-수능-공통-21","D1")],"움직이는 점 t에서 뒤집어 붙인 함수","접합점 t에서 연속이 되려면 f(t)에 관한 관계가 필요하다","t를 매개로 그래프를 뒤집는 같은 렌즈다. 접합점의 성질을 내놓는다."),
 ("D-4","B","derived",[("2024-수능-공통-14","D2"),("2022-9월-공통-20","D1")],"교점 개수 함수 ↔ 절댓값 방정식의 실근 개수 조건","둘 다 수평선과 곡선의 교점 개수 표","표면은 크게 다르지만 같은 렌즈이고, 극값 높이에서 개수가 바뀐다는 같은 성질을 내놓는다."),
 ("D-5","B","derived",[("2018-9월-나형-20","D1"),("2024-수능-공통-14","D2")],"기울어진 직선과의 교점 개수 ↔ 수평선과의 교점 개수","f+x와 수평선의 교점 개수로 바뀐다","번역 1단계(기울기 흡수)만 더 있을 뿐 같은 렌즈다."),
 ("D-6","B","derived",[("2022-9월-공통-22","D1"),("2027-수능-공통-15","D1")],"(다항식) × (극한으로 정의한 식)","둘 다 (다항식) × (f의 부호에서 나온 계단형 함수)","극한 기호 속에 f의 부호 정보가 숨어 있다. 불연속은 f의 근에서 생기고 곱해진 인수로 상쇄할 수 있다."),
 ("D-7","B","derived",[("2019-수능-나형-21","D1"),("2024-9월-공통-15","D1")],"f가 분모에 있는 함수","분모의 근에서 연속·극한 조건이 걸리면 '분자도 0'으로 번역된다","같은 렌즈다."),
 ("D-8","C","derived",[("2022-수능-공통-22","D1"),("2024-수능-공통-14","D2")],"둘 다 '실근 개수 g(t)'","앞쪽: 길이 2인 창 [t, t+2] 안의 근 개수. 뒤쪽: 수평선과의 교점","표면은 거의 같지만 렌즈가 다르다. 앞쪽은 근 사이 간격을, 뒤쪽은 극값 높이를 보여 준다."),
 ("D-9","C","derived",[("2027-수능-공통-13","D1"),("2023-6월-공통-20","D1")],"둘 다 절댓값 적분 함수","앞쪽: 매개변수가 피적분함수의 높이를 바꾼다. 뒤쪽: 매개변수가 구간을 움직인다","생김새는 같지만 미분 구조와 걸 수 있는 조건이 다르다."),
 ("D-10","C","derived",[("2017-6월-나형-29","D1"),("2027-수능-공통-21","D1")],"둘 다 최대·최소로 만든 함수","앞쪽: 두 함수 중 작은 값 → 교차점에서 꺾임. 뒤쪽: 반직선 구간의 최댓값 × 최솟값 → 극값 높이와 같은 높이의 점에서 바뀜","표면 어휘는 같지만 렌즈가 다르다."),
 ("H-1","A","hidden",[("2021-수능-나형-20","H1"),("2022-6월-공통-20","H1")],"'오직 하나의 극값'","도함수(인수의 곱)의 부호가 바뀌는 점이 1개","결합된 파생 대상도 D-2로 같다. 2026-수능-공통-15 / D3은 같은 조합에서 이 조건을 정의 안으로 옮긴 변형이다."),
 ("H-2","A","hidden",[("2022-수능-공통-22","H1"),("2024-수능-공통-14","H1")],"개수 함수의 좌우극한 합 조건","개수 함수가 특정 값을 열린구간 위에서 유지하지 않는다","같은 장치로 불연속 구조를 제약한다. 다만 결합된 파생 대상은 D-8처럼 렌즈가 다르다. 같은 조건이 다른 렌즈에 붙은 사례다."),
 ("H-3","B","hidden",[("2018-6월-나형-30","H1"),("2022-6월-공통-14","H2"),("2027-6월-공통-15","H1")],"접함 / 미분가능하지 않은 점의 개수 / 적분 부등식","특정 점이 중근이다: $h(\\alpha)=h'(\\alpha)=0$, 곧 $(x-\\alpha)^2$ 인수","서로 다른 세 언어가 같은 사실로 모인다. 위장 변형의 대표 사례다."),
 ("H-4","B","hidden",[("2025-수능-공통-21","H1"),("2026-6월-공통-21","H1"),("2019-6월-나형-28","H1"),("2026-9월-공통-13","H1")],"여러 꼴의 극한 존재 / 불연속","분모의 근에서 분자도 0이라는 근 집합 포함 관계","극한·연속이라는 언어로 근 집합 조건을 말한다. 미적분I 숨은 조건의 가장 큰 계열이다."),
 ("H-5","B","hidden",[("2023-9월-공통-22","H2"),("2027-6월-공통-21","H1")],"불연속점의 개수 / 위치","매개변수로 정의한 함수의 불연속점 = 높이가 극값과 같아지는(접하는) 순간","파생 대상(개수 함수, 최대 근 함수)은 다르지만 종착 꼴이 같다."),
 ("H-6","B","hidden",[("2020-수능-나형-30","H1"),("2022-6월-공통-22","H1"),("2027-9월-공통-21","H1")],"'서로 다른 실근이 2개'","삼차함수 $=a(x-\\alpha)^2(x-\\beta)$","사실상 같은 원자다. 표면 차이는 보조 직선(−x)의 유무뿐이라 A에 가깝다. 빈도가 높아 흔한 조건의 기준점으로 쓸 수 있다."),
 ("H-7","C","hidden",[("2022-수능-공통-20","H1"),("2027-9월-공통-21","H2")],"둘 다 '실수 전체의 집합에서 미분가능'","앞쪽: 접합점의 좌우 미분계수 일치(연립방정식). 뒤쪽: 절댓값 |q|의 근 중복도와 미분계수 크기의 관계","같은 언어지만 잡는 성질(접합점 vs 절댓값의 근)과 종착 꼴이 다르다."),
 ("H-8","C","hidden",[("2018-수능-나형-29","H1"),("2023-수능-공통-22","H1")],"'미분가능' / '연속'","앞쪽: 접합점의 값·미분계수 연립. 뒤쪽: ± 두 가지 사이를 전환할 수 없음, 곧 가지 선택","하나는 방정식을, 하나는 이산적인 선택을 준다. 겨냥(연속 vs 이산)부터 다르다."),
]

def main():
    recs = {json.loads(l)["id"]: json.loads(l) for l in open(SD / "all.jsonl")}
    out = []
    for no, cls, kind, items, surf, logic, why in PAIRS:
        its = []
        for pid, iid in items:
            r = recs[pid]
            pool = r["derived"] if kind == "derived" else r["hidden_conditions"]
            x = next(v for v in pool if v["id"] == iid)
            # 결합된 상대 항목(파생이면 그 대상을 겨냥한 숨은 조건, 숨은 조건이면 그 대상)
            if kind == "derived":
                partners = [h for h in r["hidden_conditions"] if iid in (h.get("대상") or [])]
            else:
                partners = [d for d in r["derived"] if d["id"] in (x.get("대상") or [])]
            its.append({"pid": pid, "iid": iid, "x": x, "partners": partners, "img": f"../problems/{pid}/original.png"})
        out.append({"no": no, "cls": cls, "kind": kind, "surf": surf, "logic": logic, "why": why, "items": its})
    data = json.dumps(out, ensure_ascii=False).replace("</", "<\\/")
    (SD / "similarity_pairs.html").write_text(TEMPLATE.replace("__DATA__", data), encoding="utf-8")
    print("wrote", SD / "similarity_pairs.html", len(out))

TEMPLATE = r"""<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>유사도 예시 쌍 v0</title>
<link rel="stylesheet" href="assets/katex/katex.min.css"><script src="assets/katex/katex.min.js"></script><script src="assets/katex/auto-render.min.js"></script>
<style>
body{margin:0;font-family:-apple-system,"Apple SD Gothic Neo","Noto Sans KR",sans-serif;background:#f6f7f9;color:#1d2330;font-size:14px;line-height:1.55}
header{position:sticky;top:0;z-index:5;background:#fff;border-bottom:1px solid #e5e7eb;padding:12px 24px;display:flex;gap:16px;align-items:center;flex-wrap:wrap}
header h1{font-size:17px;margin:0}
.fb button{border:1px solid #d1d5db;background:#fff;border-radius:999px;padding:4px 12px;margin-right:4px;cursor:pointer;font:inherit}
.fb button.on{background:#1d2330;color:#fff;border-color:#1d2330}
.legend span{margin-right:12px;font-size:12px}
main{padding:16px 24px 60px;max-width:1500px}
.pair{background:#fff;border:1px solid #e5e7eb;border-radius:12px;margin:14px 0;overflow:hidden}
.ph{padding:10px 16px;display:flex;gap:10px;align-items:center;border-bottom:1px solid #e5e7eb;flex-wrap:wrap}
.cls{font-weight:800;color:#fff;border-radius:6px;padding:1px 9px}.cA{background:#2563eb}.cB{background:#059669}.cC{background:#dc2626}
.no{font-weight:700}.kind{color:#6b7280;font-size:12px}
.sum{padding:10px 16px;background:#fafafa;border-bottom:1px solid #e5e7eb;display:grid;grid-template-columns:90px 1fr;gap:3px 10px}
.sum .k{color:#6b7280;font-size:12px}
.items{display:grid;gap:0}
.it{padding:12px 16px;border-right:1px solid #e5e7eb;min-width:0}
.it:last-child{border-right:none}
.it .id{font-weight:700;margin-bottom:6px}.ref{font-family:ui-monospace,monospace;font-size:12px;background:#f1f5f9;padding:0 5px;border-radius:4px}
.row{margin:4px 0}.lbl{display:block;color:#6b7280;font-size:11px;font-weight:600;letter-spacing:.02em}
.chain{display:flex;flex-wrap:wrap;gap:4px;align-items:center}.chain .s{background:#fafafa;border:1px solid #e5e7eb;border-radius:6px;padding:2px 6px}.chain .a{color:#9ca3af}
.partner{margin-top:8px;padding:6px 8px;background:#f8fafc;border:1px dashed #cbd5e1;border-radius:6px;font-size:13px}
details summary{cursor:pointer;color:#2f5bd3;font-size:12px;margin-top:6px}img{max-width:100%;border:1px solid #e5e7eb;border-radius:6px;margin-top:6px}
</style></head><body>
<header><h1>유사도 예시 쌍 v0 (미적분I)</h1>
<div class="fb" id="fb"></div>
<div class="legend"><span><b class="cls cA">A</b> 표면↑ 논리↑</span><span><b class="cls cB">B</b> 표면↓ 논리↑ (잡아내야 할 핵심)</span><span><b class="cls cC">C</b> 표면↑ 논리↓ (낮게 나와야 함)</span></div></header>
<main id="m"></main>
<script>
const P=__DATA__;const esc=s=>String(s??'').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
const F=[['all','전체'],['derived','파생 대상'],['hidden','숨은 조건'],['A','A'],['B','B'],['C','C']];let cur='all';
document.getElementById('fb').innerHTML=F.map(([k,v])=>`<button data-k="${k}">${v}</button>`).join('');
document.querySelectorAll('#fb button').forEach(b=>b.onclick=()=>{cur=b.dataset.k;draw()});
function chain(c){if(!c||!c.length)return '<span style="color:#9ca3af">없음</span>';return `<div class="chain">${c.map(s=>`<span class="s">${esc(s)}</span>`).join('<span class="a">→</span>')}</div>`}
function draw(){
 document.querySelectorAll('#fb button').forEach(b=>b.classList.toggle('on',b.dataset.k===cur));
 const L=P.filter(p=>cur==='all'||p.kind===cur||p.cls===cur);
 document.getElementById('m').innerHTML=L.map(p=>`<div class="pair"><div class="ph"><span class="cls c${p.cls}">${p.cls}</span><span class="no">${p.no}</span><span class="kind">${p.kind==='derived'?'파생 대상':'숨은 조건'}</span></div>
 <div class="sum"><span class="k">표면</span><span>${esc(p.surf)}</span><span class="k">해석하면</span><span>${esc(p.logic)}</span><span class="k">근거</span><span>${esc(p.why)}</span></div>
 <div class="items" style="grid-template-columns:repeat(${p.items.length},1fr)">${p.items.map(it=>`<div class="it">
  <div class="id">${esc(it.pid)} <span class="ref">${esc(it.iid)}</span></div>
  <div class="row"><span class="lbl">원문</span>${esc(it.x['원문'])}</div>
  <div class="row"><span class="lbl">해석된 꼴</span>${esc(it.x['해석된꼴'])}</div>
  <div class="row"><span class="lbl">사슬 (${it.x['사슬']&&it.x['사슬'].length?it.x['사슬'].length-1:0}단계)</span>${chain(it.x['사슬'])}</div>
  ${it.partners.length?`<div class="partner"><span class="lbl">${p.kind==='derived'?'이 대상에 걸린 숨은 조건':'이 조건이 걸린 파생 대상'}</span>${it.partners.map(q=>`<span class="ref">${esc(q.id)}</span> ${esc(q['원문'])}`).join('<br>')}</div>`:''}
  <details><summary>원본 문항 이미지</summary><img loading="lazy" src="${esc(it.img)}"></details></div>`).join('')}</div></div>`).join('');
 renderMathInElement(document.getElementById('m'),{delimiters:[{left:'$$',right:'$$',display:true},{left:'$',right:'$',display:false}],throwOnError:false});
}
draw();
</script></body></html>"""

if __name__ == "__main__":
    main()
