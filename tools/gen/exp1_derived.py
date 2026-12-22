"""실험 1: 파생 대상 생성 방식 비교.

방식 (베이스마다 후보 K개)
  A 기본       : 베이스 + 연결된 파생 대상만 레퍼런스로, 한 번에 K개 생성
  B 전체참조   : A + DB 파생 대상 전체 레퍼런스 + 낯섦 정의, 한 번에 K개 생성
  C 반복       : B로 시작 → (비평 → 수정) × R 라운드
  D 발산-수렴  : 짧은 아이디어 N개 발산 → 낯섦·타당성으로 K개 선택 → 상세화

평가: 모든 방식의 최종 후보를 섞고 익명화해 같은 평가자가 채점한다.
  표면 겹침(DB 전체 / 베이스·연결), 낯섦, 생각 요구, 계열 유지, 타당성

사용: python3 tools/gen/exp1_derived.py run      (생성, 이미 있으면 건너뜀)
      python3 tools/gen/exp1_derived.py eval
결과: data/processed/killer/gen_exp/exp1_*.json
"""
import sys, json, random, concurrent.futures as cf
sys.path.insert(0, __import__("os").path.dirname(__file__))
from common import *

BASES = ["2023-9월-공통-22", "2026-수능-공통-21"]
K, R, N_IDEAS = 6, 3, 20

CAND_FMT = """후보 하나의 형식 (스키마 인스턴스):
{"cid": "후보 번호",
 "원문": "문항에 실릴 정의 표현 그대로 (LaTeX, $...$). 미지 대상 f 등을 써서 정의한다",
 "해석된꼴": "이 파생 대상을 해석하면 무엇이 되는가 (수식)",
 "사슬": ["원문의 첫 표현", "→ 다음 번역", "..."],
 "렌즈": "해석하면 환원되는 작업 대상, 한 줄",
 "노출성질": ["이 렌즈가 드러내는 f의 성질"],
 "요구_미지대상": "이 파생 대상이 작동하려면 필요한 미지 대상의 꼴 (예: 최고차항 계수 1인 삼차함수 f, 실수 t)",
 "생각_요구_지점": "학생이 어디서 생각해야 하는가",
 "낯선_지점": "무엇이 처음 보는 느낌을 주는가",
 "가까운_기출": "가장 가까운 기출 항목 key와 무엇이 다른지"}"""


def base_block(bp):
    return f"""## 베이스 문항 ({bp['base']})
{bp['problem']}

### 베이스 스키마 (요약 JSON)
{bp['schema']}

### 베이스의 파생 대상
{fmt_items(bp['base_derived'], ('원문', '해석된꼴', '요약'))}

### 베이스와 논리적으로 유사하다고 판정된 다른 기출의 파생 대상
{fmt_items(bp['linked_derived'], ('원문', '해석된꼴', '요약'))}
"""


def all_block():
    return f"### {SUBJ.NAME} 킬러 기출의 파생 대상 전체 (표면이 겹치면 안 되는 대상)\n" + fmt_items(all_items("파생 대상"))


def gen_prompt(bp, full):
    return f"""당신은 수능 수학 킬러 문항 출제자다. 새 문항의 **파생 대상**을 설계한다.

{DERIVED_DEF}

{NOVELTY if full else ''}

{base_block(bp)}
{all_block() if full else ''}

## 과제
베이스의 파생 대상과 **우리 정의상 논리적으로 유사**(같은 렌즈 계열, 같은 노출 성질)하면서, **표면은 위의 어떤 기출과도 겹치지 않는** 새 파생 대상 후보 {K}개를 만들어라.
- 후보끼리도 방향이 서로 달라야 한다.
- 학생이 해석하려면 생각해야 하는 형태여야 한다. 사슬이 2단계 이상이어야 한다.
{'- 다르기만 한 것이 아니라 낯설어야 한다. 위의 낯섦 척도 4~5를 목표로 하라.' if full else ''}

{CAND_FMT}

출력: ```json {{"candidates": [ ... {K}개 ... ]}} ```"""


CRITIC = """당신은 수능 수학 킬러 문항 검토자다. 새로 설계된 **파생 대상 후보**들을 엄격하게 비평한다.

{DERIVED_DEF}

{NOVELTY}

{base}
{allb}

## 비평 항목 (후보마다)
1. **표면 겹침** (가장 중요): 위 기출 전체 중 표면(정의 표현의 장치·수식 모양·문장 패턴)이 가장 가까운 항목 key와 겹침 정도 1~5 (5 = 거의 같음)
2. **낯섦** 1~5 (위 척도)
3. **생각 요구** 1~5 (해석이 즉시 보이면 1)
4. **계열 유지**: 베이스 파생 대상과 우리 정의상 논리 유사한가 (true/false)
5. **타당성**: __SUBJ__ 범위이고, 정의가 잘 되며, 수학적으로 성립하는가 (true/false, 문제점)
6. **수정 지시**: 어떻게 바꾸면 더 낯설고 덜 겹치며 타당해지는가. 구체적으로 쓴다.

## 후보
{cands}

출력: ```json {{"reviews": [{{"cid": "...", "가까운_기출": "key", "표면겹침": 1, "낯섦": 1, "생각요구": 1, "계열유지": true, "타당성": true, "문제점": "", "수정지시": ""}}, ...]}} ```"""

REVISE = """당신은 수능 수학 킬러 문항 출제자다. 파생 대상 후보들과 검토자의 비평을 받았다. 다음 라운드의 후보 {K}개를 내라.
- 비평이 좋은 후보(표면겹침 ≤2, 낯섦 ≥4, 계열·타당성 true)는 유지하거나 다듬는다.
- 나머지는 수정 지시에 따라 고친다.
- 가장 약한 2개는 버리고, 아직 시도하지 않은 **완전히 새로운 방향**으로 교체한다.

{DERIVED_DEF}

{NOVELTY}

{base}
{allb}

## 현재 후보
{cands}

## 비평
{reviews}

{fmt}

출력: ```json {{"candidates": [ ... {K}개 ... ]}} ```"""

IDEAS = """당신은 수능 수학 킬러 문항 출제자다. 새 문항의 파생 대상 **아이디어를 넓게 발산**한다.

{DERIVED_DEF}

{NOVELTY}

{base}
{allb}

## 과제
베이스 파생 대상과 논리적으로 같은 계열(같은 렌즈 계열, 같은 노출 성질)이면서, 표면은 위의 기출 어디에도 없는 아이디어 {n}개를 한 줄씩 써라.
- 서로 최대한 다른 방향이어야 한다.
- 정의 장치, 관점, 매개변수의 역할, 대상의 종류(함수, 집합, 개수, 넓이, 거리 등)를 다양하게 섞는다.
- 다듬지 말고, 낯선 것을 우선한다.

출력: ```json {{"ideas": [{{"iid": "1", "장치": "정의 표현의 핵심, 수식 포함", "해석": "무엇으로 환원되는가"}}, ...]}} ```"""

SELECT = """다음은 파생 대상 아이디어 목록이다. 다음 세 가지를 모두 만족하는 아이디어 {k}개를 골라라.
- 가장 낯설다 (낯섦 척도 4~5).
- 표면이 기출과 겹치지 않는다.
- __SUBJ__ 범위에서 타당하다.
고른 {k}개는 서로 방향이 달라야 한다.

{NOVELTY}

{allb}

## 아이디어
{ideas}

출력: ```json {{"selected": [{{"iid": "...", "이유": "..."}}, ...]}} ```"""

ELAB = """당신은 수능 수학 킬러 문항 출제자다. 선택된 파생 대상 아이디어를 상세한 스키마 인스턴스로 다듬어라. 아이디어의 낯선 핵심은 유지하고, 수학적으로 정확하게 만든다.

{DERIVED_DEF}

{NOVELTY}

{base}

## 선택된 아이디어
{ideas}

{fmt}

출력: ```json {{"candidates": [ ... ]}} ```"""


def run_method(base, m):
    fn = f"exp1_gen_{base}_{m}.json"
    if load(fn): return fn, "skip", 0
    bp = base_pack(base); cost = 0; log = []
    bb, ab = base_block(bp), all_block()
    if m == "A":
        o, c, _ = llm(gen_prompt(bp, False)); cost += c; final = o["candidates"]
    elif m == "B":
        o, c, _ = llm(gen_prompt(bp, True)); cost += c; final = o["candidates"]
    elif m == "C":
        o, c, _ = llm(gen_prompt(bp, True)); cost += c; cands = o["candidates"]; log.append({"round": 0, "candidates": cands})
        for r in range(1, R + 1):
            cs = json.dumps(cands, ensure_ascii=False, indent=0)
            rv, c, _ = llm(CRITIC.format(DERIVED_DEF=DERIVED_DEF, NOVELTY=NOVELTY, base=bb, allb=ab, cands=cs)); cost += c
            o, c, _ = llm(REVISE.format(K=K, DERIVED_DEF=DERIVED_DEF, NOVELTY=NOVELTY, base=bb, allb=ab, cands=cs,
                                        reviews=json.dumps(rv["reviews"], ensure_ascii=False, indent=0), fmt=CAND_FMT)); cost += c
            cands = o["candidates"]; log.append({"round": r, "reviews": rv["reviews"], "candidates": cands})
        final = cands
    elif m == "D":
        o, c, _ = llm(IDEAS.format(DERIVED_DEF=DERIVED_DEF, NOVELTY=NOVELTY, base=bb, allb=ab, n=N_IDEAS)); cost += c
        ideas = o["ideas"]
        s, c, _ = llm(SELECT.format(k=K, NOVELTY=NOVELTY, allb=ab, ideas=json.dumps(ideas, ensure_ascii=False, indent=0))); cost += c
        pick = {x["iid"] for x in s["selected"]}
        chosen = [i for i in ideas if str(i["iid"]) in pick]
        e, c, _ = llm(ELAB.format(DERIVED_DEF=DERIVED_DEF, NOVELTY=NOVELTY, base=bb, ideas=json.dumps(chosen, ensure_ascii=False, indent=0), fmt=CAND_FMT)); cost += c
        final = e["candidates"]; log = [{"ideas": ideas, "selected": s["selected"]}]
    save(fn, {"base": base, "method": m, "final": final, "log": log, "cost": cost})
    return fn, f"ok {len(final)}", cost


EVAL = """당신은 수능 수학 킬러 문항 검토 위원이다. 새로 설계된 **파생 대상 후보**들을 블라인드로 채점한다. 후보가 어떤 방식으로 만들어졌는지는 모른다.

{DERIVED_DEF}

{NOVELTY}

{base}
{allb}

## 채점 항목 (후보마다)
1. **표면겹침_DB** 1~5: 위 기출 전체 중 표면(정의 장치·수식 모양·문장 패턴)이 가장 가까운 항목과의 겹침 (5 = 거의 같음). 그 항목 key도 적는다.
2. **표면겹침_베이스** 1~5: 베이스의 파생 대상, 그리고 베이스와 연결된 파생 대상과의 표면 겹침
3. **낯섦** 1~5 (위 척도). 다르기만 하고 낯설지 않으면 3 이하
4. **생각요구** 1~5
5. **계열유지** true/false: 베이스 파생 대상과 우리 정의상 논리 유사한가
6. **타당성** true/false: __SUBJ__ 범위이고 정의가 명확하며 수학적으로 성립하는가. 문제점이 있으면 적는다.
7. **한줄평**

## 후보
{cands}

출력: ```json {{"scores": [{{"eid": "...", "가까운_기출": "key", "표면겹침_DB": 1, "표면겹침_베이스": 1, "낯섦": 1, "생각요구": 1, "계열유지": true, "타당성": true, "문제점": "", "한줄평": ""}}, ...]}} ```"""


def evaluate():
    for base in BASES:
        fn = f"exp1_eval_{base}.json"
        if load(fn): print("skip", fn); continue
        pool = []
        for m in "ABCD":
            g = load(f"exp1_gen_{base}_{m}.json")
            for i, cnd in enumerate(g["final"]):
                pool.append({"method": m, "idx": i, "cand": cnd})
        random.Random(base).shuffle(pool)
        for n, p in enumerate(pool): p["eid"] = f"E{n + 1:02d}"
        bp = base_pack(base); bb, ab = base_block(bp), all_block()
        strip = lambda c: {k: v for k, v in c.items() if k not in ("cid", "가까운_기출", "낯선_지점")}
        batches = [pool[i:i + 12] for i in range(0, len(pool), 12)]
        def one(b):
            cs = json.dumps([{"eid": p["eid"], **strip(p["cand"])} for p in b], ensure_ascii=False, indent=0)
            o, c, _ = llm(EVAL.format(DERIVED_DEF=DERIVED_DEF, NOVELTY=NOVELTY, base=bb, allb=ab, cands=cs))
            return o["scores"], c
        cost = 0; S = {}
        with cf.ThreadPoolExecutor(4) as ex:
            for sc, c in ex.map(one, batches):
                cost += c; S.update({s["eid"]: s for s in sc})
        for p in pool: p["score"] = S.get(p["eid"])
        save(fn, {"base": base, "pool": pool, "cost": cost})
        print("eval", base, len(pool), f"${cost:.2f}")
    report()


def report():
    for base in BASES:
        e = load(f"exp1_eval_{base}.json")
        if not e: continue
        print("==", base)
        for m in "ABCD":
            ps = [p["score"] for p in e["pool"] if p["method"] == m and p["score"]]
            if not ps: continue
            avg = lambda k: sum(s[k] for s in ps) / len(ps)
            ok = sum(1 for s in ps if s["계열유지"] and s["타당성"])
            good = sum(1 for s in ps if s["계열유지"] and s["타당성"] and s["낯섦"] >= 4 and s["표면겹침_DB"] <= 2)
            print(f" {m}: n={len(ps)} 낯섦 {avg('낯섦'):.2f} 겹침DB {avg('표면겹침_DB'):.2f} 겹침베이스 {avg('표면겹침_베이스'):.2f} 생각 {avg('생각요구'):.2f} 계열·타당 {ok} 합격(낯섦≥4·겹침≤2) {good}")


# 과목명 치환(프롬프트 템플릿 안의 __SUBJ__)
for _n in ['CAND_FMT', 'CRITIC', 'REVISE', 'IDEAS', 'SELECT', 'ELAB', 'EVAL']:
    globals()[_n] = globals()[_n].replace('__SUBJ__', SUBJ.NAME)


if __name__ == "__main__":
    if sys.argv[1] == "run":
        jobs = [(b, m) for b in BASES for m in "ABCD"]
        tot = 0
        with cf.ThreadPoolExecutor(8) as ex:
            futs = {ex.submit(run_method, b, m): (b, m) for b, m in jobs}
            for f in cf.as_completed(futs):
                try:
                    fn, st, c = f.result(); tot += c; print(fn, st, f"${c:.2f}", f"total ${tot:.2f}", flush=True)
                except Exception as e:
                    print("FAIL", futs[f], e, flush=True)
    elif sys.argv[1] == "eval":
        evaluate()
    else:
        report()
