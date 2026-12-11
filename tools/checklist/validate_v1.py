"""3단계: 체크리스트 v1의 하드 항목을 범위(미적분I·II·대수) 기출 전부에 다시 적용한다.
사용: python3 tools/checklist/validate_v1.py run|report"""
import json, sys, random, collections, pathlib, concurrent.futures as cf
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools/gen")); sys.path.insert(0, str(ROOT / "tools/checklist"))
from common import llm
import checklist_v1 as V
from validate import pack, R, K
OUT = K / "checklist/validate_v1"; OUT.mkdir(parents=True, exist_ok=True)
SUBJ = {"미적분I", "미적분II", "대수"}
P = [r for r in R if r.get("unit") in SUBJ]
HARD = [i for i in V.ITEMS if i["level"] == "H" and i.get("scope") != "범위밖" and i["id"] not in ("K1", "L4", "M5")]

def fmt():
    out = []
    for c, n in V.CATS.items():
        its = [i for i in HARD if i["cat"] == c]
        if not its: continue
        out.append(f"\n## {c}. {n}")
        for i in its:
            out.append(f"- **{i['id']}** [적용: {i['applies']}] {i['q']}\n  - 통과: {i['pass_']}\n  - 위반: {i['fail']}")
    return "\n".join(out)

PROMPT = """당신은 평가원 수능 수학 출제·검토 위원이다. 아래는 새 킬러 문항을 검수할 **하드 제약**(하나라도 어기면 불합격) 목록이다. 이 목록을 평가원 기출에 적용해, 하드 제약이 기출을 잘못 탈락시키지 않는지 검증한다.

- **문자 그대로 엄격하게** 판정하라. 기출이라고 봐주지 않는다. 통과 기준에 적힌 예외에 해당하면 통과다.
- 교육과정·체제 관련 항목은 그 기출의 출제 시점 기준으로 판정한다.
- 문항 텍스트는 OCR이다. OCR 오류로 보이면 `OCR`로 표시한다.
- 해설은 우리가 쓴 것이다. 문항이 요구하는 풀이로 판정한다.
- 각 문항에 대해 **위반한 하드 항목만** 적는다. 애매하면 `경계`로 적고 수정 제안을 붙인다.

# 하드 제약 (체크리스트 v1)
{items}

# 문항
{problems}

출력: ```json {{"results": [{{"id": "문항 id", "위반": [{{"c": "항목 id", "종류": "위반|경계|OCR", "근거": "한두 문장", "수정제안": "경계일 때"}}]}}, ...]}} ```"""

def run():
    ps = P[:]; random.Random(5).shuffle(ps); B = 12
    bs = [ps[i:i + B] for i in range(0, len(ps), B)]; items = fmt()
    def go(i):
        f = OUT / f"llm_{i:02d}.json"
        if f.exists(): return i, 0
        obj, cost, _ = llm(PROMPT.format(items=items, problems="\n\n".join(pack(r) for r in bs[i])))
        if "results" not in obj: raise RuntimeError(f"batch {i} 형식 오류")
        obj["ids"] = [r["id"] for r in bs[i]]; obj["cost"] = cost
        f.write_text(json.dumps(obj, ensure_ascii=False, indent=1)); return i, cost
    with cf.ThreadPoolExecutor(6) as ex:
        for fu in cf.as_completed([ex.submit(go, i) for i in range(len(bs))]):
            try: i, c = fu.result(); print("batch", i, f"${c:.2f}", flush=True)
            except Exception as e: print("ERR", e, flush=True)

if __name__ == "__main__":
    print(len(P), "문항,", len(HARD), "하드 항목")
    if sys.argv[1] == "run": run()
