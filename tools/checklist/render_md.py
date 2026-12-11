"""체크리스트 데이터(checklist_v*.py)를 마크다운 문서로 만든다.
사용: python3 tools/checklist/render_md.py v1
- v1이면 범위(SCOPE), 기출 검증 통계(validate/, validate_v1/), 변경 이력(CHANGES)을 함께 넣는다.
"""
import sys, importlib, pathlib, json, glob, collections
ROOT = pathlib.Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT / "tools/checklist"))
CK = ROOT / "data/processed/killer/checklist"
v = sys.argv[1] if len(sys.argv) > 1 else "v1"
m = importlib.import_module(f"checklist_{v}")
SUBJ = {"미적분I", "미적분II", "대수"}
unit = {json.loads(l)["id"]: json.loads(l).get("unit") for l in open(ROOT / "data/processed/killer/killers.jsonl")}
N = sum(1 for u in unit.values() if u in SUBJ)


def stats(folder):
    """범위 안 기출에서 항목별 (위반, 경계) 수."""
    c = collections.defaultdict(lambda: [0, 0])
    for f in glob.glob(str(CK / folder / "llm_*.json")):
        for r in json.load(open(f))["results"]:
            if unit.get(r["id"]) not in SUBJ: continue
            for x in r.get("위반", []):
                if x.get("종류") == "위반": c[x["c"]][0] += 1
                elif x.get("종류") == "경계": c[x["c"]][1] += 1
    return c


S0 = stats("validate"); S1 = stats("validate_v1") if (CK / "validate_v1").exists() else {}
ins = [i for i in m.ITEMS if i.get("scope") != "범위밖"]
out = [i for i in m.ITEMS if i.get("scope") == "범위밖"]
H = [i for i in ins if i["level"] == "H"]; S = [i for i in ins if i["level"] == "S"]


def rate(i):
    if i["level"] == "H":
        if i["id"] in ("K1", "L4", "M5"): return "새 문항에만 적용"
        if not S1: return f"v0 검증: 위반 {S0[i['id']][0]} · 경계 {S0[i['id']][1]}"
        a, b = S1.get(i["id"], [0, 0])
        return f"기출 {N}문항 재검증(v1): 위반 **{a}** · 경계 {b}"
    a = S0[i["id"]][0]
    return f"기출 {N}문항 중 위반 {a} → 준수율 약 {100 - 100 * a / N:.0f}% (v0 기준 판정)"


L = [f"# 문항 검수 체크리스트 {v} (과목 공통)", ""]
if hasattr(m, "SCOPE"): L += [f"**범위**: {m.SCOPE}", ""]
L += [f"- 항목 {len(ins)}개: **하드 {len(H)}**(하나라도 위반이면 불합격) / **소프트 {len(S)}**(최대한 지킴. 구조상 불가하면 사유를 남기고 허용)",
      "- 소프트 우선순위: **상** = 시대인재 '반려급'이거나 기출 대다수가 지킴 / **중** = 권장 / **하** = 참고",
      "- 판정 방법: 자동(스크립트) / 읽기(발문만 읽고 판정) / 풀이(풀이를 따라가며 판정) / 계산(sympy 등으로 검증)",
      "- 근거: '기출' = 킬러 기출 관찰, '시대' = 시대인재 피드백 유형 ID",
      f"- 기출 검증: 범위 안 킬러 기출 {N}문항(미적분I·미적분II·대수)에 적용한 결과를 항목마다 붙였다", ""]
hv0=[sum(S0[i['id']]) for i in H]; hv0w=sum(S0[i['id']][0] for i in H); hv0b=sum(S0[i['id']][1] for i in H)
hv1w=sum(S1.get(i['id'],[0,0])[0] for i in H) if S1 else 0; hv1b=sum(S1.get(i['id'],[0,0])[1] for i in H) if S1 else 0
L += ["## 기출 검증 요약", "", f"| 단계 | 하드 항목이 기출을 위반으로 판정 | 경계 |", "|---|---|---|",
      f"| v0 (기출 {N}문항, 범위 안) | {hv0w} | {hv0b} |", f"| v1 재검증 | {hv1w} | {hv1b} |", "",
      "- v0에서 걸린 사례의 대부분은 항목 정의가 너무 문자 그대로였던 경우다. v1에서 기준을 고쳤다(부록 B).",
      "- v1 재검증의 경계 사례는 다시 반영했다. 남은 **실제 기출 위반**은 항목을 고치지 않고 위반으로 남겼다. 새 문항에는 더 엄격하게 적용한다는 뜻이다.",
      "  - A2: 2017-6월-가형-21 (변수분리 미분방정식으로 f를 바로 구해 핵심 단계를 건너뜀)",
      "  - B7: 2019-6월-가형-30, 2022-수능-미적분-30 (도함수의 연속성 없이 도함수를 적분)",
      "  - F1: 2017-6월-가형-29 (성분 중복), 2019-9월-나형-30 (방향만 안내하는 중복 조건)",
      "  - B14: 2017-6월-가형-20 (e의 근삿값 비교를 단서 없이 요구)",
      "- 소프트 항목은 기출 준수율을 항목마다 붙였다. 기출에도 쉬운 킬러, 계산형 킬러가 있으므로 소프트는 '좋은 문항'의 기준이다.", ""]
L.append("## 카테고리 요약\n\n| 카테고리 | 하드 | 소프트 |\n|---|---|---|")
for c, n in m.CATS.items():
    h = sum(1 for i in H if i["cat"] == c); s = sum(1 for i in S if i["cat"] == c)
    if h or s: L.append(f"| {c}. {n} | {h} | {s} |")
L.append("\n## 한눈에 보기: 하드 제약\n")
for i in H: L.append(f"- **{i['id']}** {i['q']}")
for c, n in m.CATS.items():
    its = [i for i in ins if i["cat"] == c]
    if not its: continue
    L.append(f"\n## {c}. {n}\n")
    for i in sorted(its, key=lambda x: (x["level"] != "H", x["id"])):
        lv = "🔴 하드" if i["level"] == "H" else f"🟡 소프트·{i['pri']}"
        L.append(f"### {i['id']} · {lv}\n**{i['q']}**\n\n- 적용: {i['applies']} · 판정: {i['how']}\n- ✅ 통과: {i['pass_']}\n- ❌ 위반: {i['fail']}\n- 근거: {i['src']}\n- 기출 검증: {rate(i)}\n")
if out:
    L.append("\n## 부록 A. 범위 밖으로 뺀 항목\n")
    for i in out: L.append(f"- **{i['id']}** {i['q']} — {m.OUT_OF_SCOPE[i['id']]}")
if hasattr(m, "CHANGES"):
    L.append("\n## 부록 B. v0 → v1 변경 이력\n\n| 항목 | 바꾼 것 | 이유 |\n|---|---|---|")
    for a, b, c in m.CHANGES: L.append(f"| {a} | {b} | {c} |")
p = ROOT / f"docs/checklist_{v}.md"; p.write_text("\n".join(L)); print(p, len(L))
