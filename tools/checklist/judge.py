"""드래프트 문항 하나를 체크리스트 v1의 범위 안 항목 전부로 판정한다.
사용: python3 tools/checklist/judge.py <draft.md> <out.json>"""
import json, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools/gen")); sys.path.insert(0, str(ROOT / "tools/checklist"))
from common import llm
import checklist_v1 as V
ITEMS = [i for i in V.ITEMS if i.get("scope") != "범위밖"]

def fmt():
    out = []
    for c, n in V.CATS.items():
        its = [i for i in ITEMS if i["cat"] == c]
        if not its: continue
        out.append(f"\n## {c}. {n}")
        for i in its:
            lv = "하드" if i["level"] == "H" else f"소프트·{i['pri']}"
            out.append(f"- **{i['id']}** ({lv}) [적용: {i['applies']}] {i['q']}\n  - 통과: {i['pass_']}\n  - 위반: {i['fail']}")
    return "\n".join(out)

PROMPT = """당신은 평가원 수능 수학 출제·검토 위원이다. 아래 새 킬러 문항 드래프트를 체크리스트 v1의 **모든 항목**으로 판정한다.

- 문자 그대로 엄격하게 판정한다. 새 문항이므로 기출 관행을 근거로 봐주지 않는다. 다만 통과 기준에 적힌 예외는 인정한다.
- 의도한 풀이가 맞는지 직접 따라가며 확인하라. 풀이에 오류가 있으면 B 항목에서 지적한다.
- 항목마다 판정: `통과` | `위반` | `경계` | `해당없음`. 위반·경계에는 근거와 구체적인 수정 제안을 붙인다.
- 출제 의도를 '~을 이용하여 ~을 구할 수 있는가?' 한 문장으로 쓴다.
- 마지막에 종합: 하드 위반 수, 소프트 위반 수, 가장 먼저 고칠 3가지.

# 체크리스트 v1
{items}

# 드래프트
{draft}

출력: ```json {{"출제의도": "...", "판정": [{{"c": "항목 id", "결과": "통과|위반|경계|해당없음", "근거": "위반·경계일 때", "수정제안": "위반·경계일 때"}}, ...(모든 항목)], "종합": {{"하드위반": n, "소프트위반": n, "우선수정": ["...", "...", "..."]}}}} ```"""

STRICT = """
# 엄격 모드 추가 규칙
- 의도한 풀이·정답은 주지 않는다. **먼저 직접 풀어** 답과 유일성을 확인한 뒤 판정한다.
- `통과`에도 반드시 근거 한 줄을 적는다(발문의 어느 구절을 보고 통과로 봤는지). 근거를 댈 수 없으면 `경계`다.
- 평가원 실제 발문 문체를 기준으로, 기출에서 본 적 없는 표현은 관행 항목에서 `경계` 이상으로 본다.
- 출력 JSON에 "직접풀이": {"답": ..., "유일성": "..."} 를 추가한다.
"""

if __name__ == "__main__":
    draft = pathlib.Path(sys.argv[1]).read_text()
    strict = "--strict" in sys.argv
    if strict: draft = draft.split("정답:")[0]
    obj, cost, _ = llm(PROMPT.format(items=fmt(), draft=draft) + (STRICT if strict else ""))
    obj["cost"] = cost
    pathlib.Path(sys.argv[2]).write_text(json.dumps(obj, ensure_ascii=False, indent=1)); print("cost", cost, "items", len(obj.get("판정", [])))
