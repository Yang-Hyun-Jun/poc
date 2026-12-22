"""실험 2: 파생 대상이 정해졌을 때 미지 대상을 정하는 방식 비교.

입력: 실험 1 평가에서 상위 파생 대상 (베이스마다 TOP개; 계열·타당 통과, 낯섦 높고 표면겹침 낮은 순)
방식
  A 자유정의 : 파생 대상의 렌즈가 가장 풍부하게 작동하도록 미지 대상을 자유롭게 정의
  B 메뉴선택 : 기출 미지 대상 꼴 빈도표(메뉴) 안에서 선택
  C 베이스유지: 베이스 문항의 미지 대상을 유지하고 최소한만 조정
평가: 렌즈 작동, 자유도 적정성, 자연스러움, 숨은 조건 여지(블라인드)

사용: python3 tools/gen/exp2_unknown.py run | eval
"""
import sys, json, random, collections, concurrent.futures as cf
sys.path.insert(0, __import__("os").path.dirname(__file__))
from common import *
from exp1_derived import BASES

TOP = 3

FMT = """출력 형식 (파생 대상마다 하나):
{"did": "파생 대상 id",
 "미지대상": [{"기호": "f", "종류": "함수|상수", "주어진정보": "예: 최고차항 계수 1인 삼차함수", "자유도": 3}],
 "자유도_합": 4,
 "파생대상_재정의": "미지 대상에 맞춰 파생 대상 원문을 조정했다면 그 원문 (아니면 빈 문자열)",
 "렌즈_작동": "이 미지 대상에서 파생 대상이 어떤 성질을 어떻게 드러내는가",
 "숨은조건_여지": "자유도를 어떤 종류의 숨은 조건들이 나눠 정하게 될지 예상",
 "선택_이유": ""}"""


def menu():
    c = con()
    U = [json.loads(r[0]) for r in c.execute("SELECT extra FROM items WHERE kind='미지 대상'")]
    cnt = collections.Counter((e.get("종류"), e.get("주어진정보") or "") for e in U)
    return "\n".join(f"- {k[0]} / {k[1]} (기출 {v}회)" for k, v in cnt.most_common() if v >= 2)


def top_derived(base):
    e = load(f"exp1_eval_{base}.json")
    ok = [p for p in e["pool"] if p["score"] and p["score"]["계열유지"] and p["score"]["타당성"]]
    ok.sort(key=lambda p: (-p["score"]["낯섦"], p["score"]["표면겹침_DB"], -p["score"]["생각요구"]))
    return [{"did": p["eid"], **{k: p["cand"].get(k) for k in ("원문", "해석된꼴", "사슬", "렌즈", "노출성질", "요구_미지대상")}} for p in ok[:TOP]]


PROMPT = """당신은 수능 수학 킬러 문항 출제자다. 새 문항의 **파생 대상**이 정해졌다. 이제 **미지 대상**(학생이 결정해야 하는 함수나 상수)을 정한다.

- 미지 대상의 자유도는 뒤에서 숨은 조건과 직접 조건이 정확히 결정해야 한다.
- 킬러 문항이므로 숨은 조건 2~3개가 자유도의 대부분을 나눠 정하는 구조가 이상적이다.

{DERIVED_DEF}

## 베이스 문항 ({base})
{problem}
베이스 스키마의 미지 대상: {base_unknowns}

## 새 파생 대상
{derived}

## 방식
{method}

{FMT}

출력: ```json {{"results": [ ... ]}} ```"""

METHODS = {
    "A": "파생 대상의 렌즈가 **가장 풍부하게 작동**하도록 미지 대상을 자유롭게 정의하라. 함수의 차수, 계수 조건, 추가 상수, 매개변수 등을 렌즈에 맞춰 고른다. 기출의 관습에 얽매이지 않아도 된다. 다만 __SUBJ__ 범위여야 한다.",
    "B": "아래 **기출 미지 대상 꼴 메뉴** 안에서만 골라라. 필요하면 상수를 추가할 수 있다. 메뉴:\n{menu}",
    "C": "**베이스 문항의 미지 대상을 그대로 유지**하라. 파생 대상이 작동하지 않으면 최소한으로만 조정하고, 조정한 내용을 선택_이유에 적는다.",
}

EVAL = """당신은 수능 수학 킬러 문항 검토 위원이다. 같은 파생 대상들에 대해 서로 다른 방식으로 정한 **미지 대상** 설계안을 블라인드로 채점한다.

{DERIVED_DEF}

## 파생 대상
{derived}

## 설계안
{cands}

## 채점 항목 (설계안마다)
1. **렌즈작동** 1~5: 이 미지 대상에서 파생 대상이 의미 있는 성질을 풍부하게 드러내는가. 파생 대상이 무력해지면 1.
2. **자유도적정** 1~5: 자유도가 숨은 조건 2~3개와 직접 조건으로 정확히 결정되기에 적당한가. 너무 적거나 많으면 낮게 준다.
3. **자연스러움** 1~5: 수능 문항의 미지 대상으로 자연스러운가.
4. **숨은조건여지** 1~5: 새롭고 낯선 숨은 조건이 들어갈 여지가 큰가.
5. **문제점**

출력: ```json {{"scores": [{{"uid": "...", "렌즈작동": 1, "자유도적정": 1, "자연스러움": 1, "숨은조건여지": 1, "문제점": ""}}, ...]}} ```"""


def run():
    jobs = []
    for base in BASES:
        D = top_derived(base); bp = base_pack(base)
        bu = json.dumps(json.loads(bp["schema"])["unknowns"], ensure_ascii=False)
        for m in "ABC":
            fn = f"exp2_gen_{base}_{m}.json"
            if load(fn): continue
            meth = METHODS[m].format(menu=menu()) if m == "B" else METHODS[m]
            jobs.append((fn, base, m, D, PROMPT.format(DERIVED_DEF=DERIVED_DEF, base=base, problem=bp["problem"], base_unknowns=bu,
                                                     derived=json.dumps(D, ensure_ascii=False, indent=0), method=meth, FMT=FMT)))
    def one(j):
        fn, base, m, D, pr = j
        o, c, _ = llm(pr); save(fn, {"base": base, "method": m, "derived": D, "results": o["results"], "cost": c}); return fn, c
    with cf.ThreadPoolExecutor(6) as ex:
        for fn, c in ex.map(one, jobs): print(fn, f"${c:.2f}", flush=True)


def evaluate():
    for base in BASES:
        fn = f"exp2_eval_{base}.json"
        if load(fn): continue
        pool = []
        for m in "ABC":
            g = load(f"exp2_gen_{base}_{m}.json")
            for r in g["results"]: pool.append({"method": m, "res": r})
        random.Random(base).shuffle(pool)
        for n, p in enumerate(pool): p["uid"] = f"U{n + 1:02d}"
        D = load(f"exp2_gen_{base}_A.json")["derived"]
        cs = json.dumps([{"uid": p["uid"], **{k: v for k, v in p["res"].items() if k != "선택_이유"}} for p in pool], ensure_ascii=False, indent=0)
        o, c, _ = llm(EVAL.format(DERIVED_DEF=DERIVED_DEF, derived=json.dumps(D, ensure_ascii=False, indent=0), cands=cs))
        S = {s["uid"]: s for s in o["scores"]}
        for p in pool: p["score"] = S.get(p["uid"])
        save(fn, {"base": base, "pool": pool, "cost": c}); print("eval", base, f"${c:.2f}")
    for base in BASES:
        e = load(f"exp2_eval_{base}.json"); print("==", base)
        for m in "ABC":
            ps = [p["score"] for p in e["pool"] if p["method"] == m and p["score"]]
            avg = lambda k: sum(s[k] for s in ps) / len(ps)
            print(f" {m}: 렌즈 {avg('렌즈작동'):.2f} 자유도 {avg('자유도적정'):.2f} 자연 {avg('자연스러움'):.2f} 여지 {avg('숨은조건여지'):.2f}")


# 과목명 치환(프롬프트 템플릿 안의 __SUBJ__)
for _n in ['FMT', 'PROMPT', 'EVAL']:
    globals()[_n] = globals()[_n].replace('__SUBJ__', SUBJ.NAME)
METHODS = {k: v.replace('__SUBJ__', SUBJ.NAME) for k, v in METHODS.items()}


if __name__ == "__main__":
    {"run": run, "eval": evaluate}[sys.argv[1]]()
