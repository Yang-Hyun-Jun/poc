"""실험 3: (파생 대상, 미지 대상)이 정해졌을 때 숨은 조건을 만드는 방식 비교.

입력: 실험 2 평가에서 베이스마다 상위 COMBO개 (파생 대상 + 미지 대상) 조합
방식 (조합마다 후보 K개)
  A 기본       : 베이스 + 금지 목록(베이스·연결 문항의 숨은 조건)만 레퍼런스, 한 번에 K개
  B 전체참조   : A + DB 숨은 조건 전체 + 낯섦 정의, 한 번에 K개
  C 반복       : B로 시작 → (비평 → 수정) × R
  D 발산-수렴  : 아이디어 N개 → K개 선택 → 상세화
평가(블라인드): 표면겹침(DB, 금지 목록), 논리겹침(금지 목록), 낯섦, 어울림, 성립가능성, 생각요구

사용: python3 tools/gen/exp3_hidden.py run | eval
"""
import sys, json, random, concurrent.futures as cf
sys.path.insert(0, __import__("os").path.dirname(__file__))
from common import *
from exp1_derived import BASES

K, R, N_IDEAS, COMBO = 6, 3, 20, 2

HID_DEF = """### 숨은 조건의 정의
- 숨은 조건은 **위장된 언어로 대수적 사실 하나를 말하는 문장**이다.
  - 위장된 언어: 극한, 미분가능성, 개수, 적분 등식·부등식, 불연속점 등
  - 대수적 사실(종착 꼴): 중근, 근 집합 포함, 부호 변화 위치, 극값 높이 등
- 학생은 이 조건을 여러 단계(사슬)에 걸쳐 번역해야 비로소 쓸 수 있다.
- 좋은 숨은 조건은 다음을 모두 만족한다.
  - **파생 대상과 어울린다.** 파생 대상이 드러내는 성질을 잡는다. 파생 대상을 바꾸면 의미가 사라진다.
  - 미지 대상의 자유도 일부를 결정한다.
  - 경우를 나누게 하고(분기), 다른 조건과 함께 일부 경우를 지우게(배제) 만든다."""

CAND_FMT = """후보 하나의 형식 (스키마 인스턴스):
{"cid": "후보 번호",
 "원문": "문항에 실릴 조건 문장 그대로 (LaTeX)",
 "해석된꼴": "이 조건이 최종적으로 강제하는 대수적 사실 (수식)",
 "사슬": ["원문", "→ 번역", "..."],
 "대상": "어느 파생 대상 또는 미지 대상에 걸리는가",
 "잡는_성질": "파생 대상이 드러내는 성질 중 무엇을 잡는가",
 "결정하는_자유도": "미지 대상의 자유도 중 무엇을 몇 개 정하는가",
 "여는_분기": "이 조건을 쓰려면 어떤 경우를 나누게 되며, 어떤 경우가 지워지는가",
 "낯선_지점": "무엇이 처음 보는 느낌을 주는가",
 "가까운_기출": "가장 가까운 기출 조건 key와 무엇이 다른지"}"""


def combos(base):
    e = load(f"exp2_eval_{base}.json")
    ps = [p for p in e["pool"] if p["score"]]
    sc = lambda s: s["렌즈작동"] + s["자유도적정"] + s["자연스러움"] + s["숨은조건여지"]
    ps.sort(key=lambda p: -sc(p["score"]))
    D = {d["did"]: d for d in load(f"exp2_gen_{base}_A.json")["derived"]}
    out, seen = [], set()
    for p in ps:
        did = p["res"]["did"]
        if did in seen or did not in D: continue
        seen.add(did)
        d = dict(D[did])
        if p["res"].get("파생대상_재정의"): d["원문"] = p["res"]["파생대상_재정의"]
        out.append({"cid": f"{did}+{p['uid']}", "파생대상": d, "미지대상": p["res"]["미지대상"], "자유도_합": p["res"].get("자유도_합"),
                    "렌즈_작동": p["res"].get("렌즈_작동")})
        if len(out) == COMBO: break
    return out


def ctx(bp, combo, full):
    s = f"""## 베이스 문항 ({bp['base']})
{bp['problem']}

## 새 문항의 미지 대상
{json.dumps(combo['미지대상'], ensure_ascii=False)} (자유도 합 {combo['자유도_합']})

## 새 문항의 파생 대상
{json.dumps(combo['파생대상'], ensure_ascii=False, indent=0)}
렌즈 작동: {combo.get('렌즈_작동')}

## 금지 목록: 베이스 문항과 그에 연결된 기출 문항들이 쓴 숨은 조건
여기 있는 조건과는 **표면도 논리(종착 꼴)도 같으면 안 된다.**
{fmt_items(bp['banned_hidden'], ('원문', '해석된꼴'))}
"""
    if full:
        s += f"\n## {SUBJ.NAME} 킬러 기출의 숨은 조건 전체 (표면이 겹치면 안 된다)\n" + fmt_items(all_items("숨은 조건"), ("원문", "해석된꼴"))
    return s


GEN = """당신은 수능 수학 킬러 문항 출제자다. 정해진 미지 대상과 파생 대상에 걸 **숨은 조건**을 설계한다.

{HID_DEF}

{NOVELTY}

{ctx}

## 과제
숨은 조건 후보 {K}개를 만들어라.
- 파생 대상과 어울려야 한다.
- 금지 목록과 표면도 논리도 달라야 한다.
- 기출 전체와 표면이 겹치지 않아야 한다.
- **굉장히 새롭게 보여야 한다.** 다르기만 한 것이 아니라 낯설어야 한다(낯섦 4~5).
- 후보끼리 서로 다른 방향이어야 한다.

{fmt}

출력: ```json {{"candidates": [ ... ]}} ```"""

CRITIC = """당신은 수능 수학 킬러 문항 검토자다. **숨은 조건 후보**를 엄격하게 비평한다.

{HID_DEF}

{NOVELTY}

{ctx}

## 비평 항목 (후보마다)
1. **표면겹침_DB** 1~5 (가장 중요): 기출 전체 중 표면이 가장 가까운 조건 key와 겹침 정도
2. **금지겹침** 1~5: 금지 목록과 표면 또는 논리가 겹치는 정도
3. **낯섦** 1~5
4. **어울림** 1~5: 파생 대상이 드러내는 성질을 실제로 잡는가
5. **성립가능성** true/false: 조건을 만족하는 미지 대상이 존재하고, 다른 조건과 함께 결정될 수 있는가
6. **수정지시**: 구체적으로

## 후보
{cands}

출력: ```json {{"reviews": [{{"cid": "...", "가까운_기출": "key", "표면겹침_DB": 1, "금지겹침": 1, "낯섦": 1, "어울림": 1, "성립가능성": true, "문제점": "", "수정지시": ""}}, ...]}} ```"""

REVISE = """당신은 수능 수학 킬러 문항 출제자다. 숨은 조건 후보와 비평을 받았다. 다음 라운드의 후보 {K}개를 내라.
- 좋은 후보는 유지하거나 다듬는다.
- 나머지는 수정 지시에 따라 고친다.
- 가장 약한 2개는 아직 시도하지 않은 완전히 새로운 방향으로 교체한다.

{HID_DEF}

{NOVELTY}

{ctx}

## 현재 후보
{cands}

## 비평
{reviews}

{fmt}

출력: ```json {{"candidates": [ ... ]}} ```"""

IDEAS = """당신은 수능 수학 킬러 문항 출제자다. 정해진 미지 대상과 파생 대상에 걸 **숨은 조건 아이디어를 넓게 발산**한다.

{HID_DEF}

{NOVELTY}

{ctx}

## 과제
아이디어 {n}개를 한 줄씩 써라.
- 파생 대상과 어울려야 한다.
- 금지 목록과 다르고, 기출 어디에도 없는 표면이어야 한다.
- 서로 최대한 다른 방향이어야 한다. 위장 언어, 잡는 성질, 조건의 형식(등식, 부등식, 집합, 개수, 극한, 적분 등)을 다양하게 섞는다.
- 낯선 것을 우선한다.

출력: ```json {{"ideas": [{{"iid": "1", "조건": "원문 핵심(수식)", "강제하는_사실": "..."}}, ...]}} ```"""

SELECT = """다음 숨은 조건 아이디어 중에서 아래를 모두 만족하는 {k}개를 골라라.
- 가장 낯설다.
- 표면이 기출과 겹치지 않는다.
- 금지 목록과 다르다.
- 파생 대상과 어울리고 성립 가능하다.
고른 {k}개는 서로 방향이 달라야 한다.

{NOVELTY}

{ctx}

## 아이디어
{ideas}

출력: ```json {{"selected": [{{"iid": "...", "이유": "..."}}, ...]}} ```"""

ELAB = """선택된 숨은 조건 아이디어를 상세한 스키마 인스턴스로 다듬어라. 낯선 핵심은 유지하고 수학적으로 정확하게 만든다.

{HID_DEF}

{ctx}

## 선택된 아이디어
{ideas}

{fmt}

출력: ```json {{"candidates": [ ... ]}} ```"""


def run_method(base, ci, combo, m):
    fn = f"exp3_gen_{base}_c{ci}_{m}.json"
    if load(fn): return fn, "skip", 0
    bp = base_pack(base); cost = 0; log = []
    cA, cB = ctx(bp, combo, False), ctx(bp, combo, True)
    G = lambda c: GEN.format(HID_DEF=HID_DEF, NOVELTY=NOVELTY, ctx=c, K=K, fmt=CAND_FMT)
    if m == "A":
        o, c, _ = llm(G(cA)); cost += c; final = o["candidates"]
    elif m == "B":
        o, c, _ = llm(G(cB)); cost += c; final = o["candidates"]
    elif m == "C":
        o, c, _ = llm(G(cB)); cost += c; cands = o["candidates"]; log.append({"round": 0, "candidates": cands})
        for r in range(1, R + 1):
            cs = json.dumps(cands, ensure_ascii=False, indent=0)
            rv, c, _ = llm(CRITIC.format(HID_DEF=HID_DEF, NOVELTY=NOVELTY, ctx=cB, cands=cs)); cost += c
            o, c, _ = llm(REVISE.format(K=K, HID_DEF=HID_DEF, NOVELTY=NOVELTY, ctx=cB, cands=cs,
                                        reviews=json.dumps(rv["reviews"], ensure_ascii=False, indent=0), fmt=CAND_FMT)); cost += c
            cands = o["candidates"]; log.append({"round": r, "reviews": rv["reviews"], "candidates": cands})
        final = cands
    elif m == "D":
        o, c, _ = llm(IDEAS.format(HID_DEF=HID_DEF, NOVELTY=NOVELTY, ctx=cB, n=N_IDEAS)); cost += c; ideas = o["ideas"]
        s, c, _ = llm(SELECT.format(k=K, NOVELTY=NOVELTY, ctx=cB, ideas=json.dumps(ideas, ensure_ascii=False, indent=0))); cost += c
        pick = {str(x["iid"]) for x in s["selected"]}
        chosen = [i for i in ideas if str(i["iid"]) in pick]
        e, c, _ = llm(ELAB.format(HID_DEF=HID_DEF, ctx=cA, ideas=json.dumps(chosen, ensure_ascii=False, indent=0), fmt=CAND_FMT)); cost += c
        final = e["candidates"]; log = [{"ideas": ideas, "selected": s["selected"]}]
    save(fn, {"base": base, "combo": combo, "method": m, "final": final, "log": log, "cost": cost})
    return fn, f"ok {len(final)}", cost


EVAL = """당신은 수능 수학 킬러 문항 검토 위원이다. 정해진 미지 대상과 파생 대상에 대해 설계된 **숨은 조건 후보**들을 블라인드로 채점한다.

{HID_DEF}

{NOVELTY}

{ctx}

## 채점 항목 (후보마다)
1. **표면겹침_DB** 1~5: 기출 전체 중 표면이 가장 가까운 조건과의 겹침. key도 적는다.
2. **표면겹침_금지** 1~5: 금지 목록과의 표면 겹침
3. **논리겹침_금지** true/false: 금지 목록의 어떤 조건과 종착 꼴과 잡는 성질이 같은가
4. **낯섦** 1~5
5. **어울림** 1~5
6. **생각요구** 1~5
7. **성립가능성** true/false. 문제점을 적는다.
8. **한줄평**

## 후보
{cands}

출력: ```json {{"scores": [{{"eid": "...", "가까운_기출": "key", "표면겹침_DB": 1, "표면겹침_금지": 1, "논리겹침_금지": false, "낯섦": 1, "어울림": 1, "생각요구": 1, "성립가능성": true, "문제점": "", "한줄평": ""}}, ...]}} ```"""


def run():
    jobs = []
    for base in BASES:
        C = combos(base); save(f"exp3_combos_{base}.json", C)
        for ci, combo in enumerate(C):
            for m in "ABCD": jobs.append((base, ci, combo, m))
    tot = 0
    with cf.ThreadPoolExecutor(8) as ex:
        futs = {ex.submit(run_method, *j): j[:2] + (j[3],) for j in jobs}
        for f in cf.as_completed(futs):
            try:
                fn, st, c = f.result(); tot += c; print(fn, st, f"${c:.2f}", f"total ${tot:.2f}", flush=True)
            except Exception as e:
                print("FAIL", futs[f], e, flush=True)


def evaluate():
    for base in BASES:
        C = load(f"exp3_combos_{base}.json")
        for ci, combo in enumerate(C):
            fn = f"exp3_eval_{base}_c{ci}.json"
            if load(fn): continue
            pool = []
            for m in "ABCD":
                g = load(f"exp3_gen_{base}_c{ci}_{m}.json")
                for i, cnd in enumerate(g["final"]): pool.append({"method": m, "idx": i, "cand": cnd})
            random.Random(base + str(ci)).shuffle(pool)
            for n, p in enumerate(pool): p["eid"] = f"E{n + 1:02d}"
            cB = ctx(base_pack(base), combo, True)
            strip = lambda c: {k: v for k, v in c.items() if k not in ("cid", "가까운_기출", "낯선_지점")}
            batches = [pool[i:i + 12] for i in range(0, len(pool), 12)]
            def one(b):
                cs = json.dumps([{"eid": p["eid"], **strip(p["cand"])} for p in b], ensure_ascii=False, indent=0)
                o, c, _ = llm(EVAL.format(HID_DEF=HID_DEF, NOVELTY=NOVELTY, ctx=cB, cands=cs)); return o["scores"], c
            S = {}; cost = 0
            with cf.ThreadPoolExecutor(4) as ex:
                for sc, c in ex.map(one, batches): cost += c; S.update({s["eid"]: s for s in sc})
            for p in pool: p["score"] = S.get(p["eid"])
            save(fn, {"base": base, "combo": combo, "pool": pool, "cost": cost}); print("eval", fn, f"${cost:.2f}")
    report()


def report():
    for base in BASES:
        C = load(f"exp3_combos_{base}.json") or []
        for ci in range(len(C)):
            e = load(f"exp3_eval_{base}_c{ci}.json")
            if not e: continue
            print("==", base, "combo", ci, C[ci]["cid"])
            for m in "ABCD":
                ps = [p["score"] for p in e["pool"] if p["method"] == m and p["score"]]
                if not ps: continue
                avg = lambda k: sum(s[k] for s in ps) / len(ps)
                good = sum(1 for s in ps if s["성립가능성"] and not s["논리겹침_금지"] and s["낯섦"] >= 4 and s["표면겹침_DB"] <= 2 and s["어울림"] >= 4)
                print(f" {m}: 낯섦 {avg('낯섦'):.2f} 겹침DB {avg('표면겹침_DB'):.2f} 겹침금지 {avg('표면겹침_금지'):.2f} 어울림 {avg('어울림'):.2f} 생각 {avg('생각요구'):.2f} 성립 {sum(s['성립가능성'] for s in ps)}/{len(ps)} 합격 {good}")


# 과목명 치환(프롬프트 템플릿 안의 __SUBJ__)
for _n in ['HID_DEF', 'CAND_FMT', 'GEN', 'CRITIC', 'REVISE', 'IDEAS', 'SELECT', 'ELAB', 'EVAL']:
    globals()[_n] = globals()[_n].replace('__SUBJ__', SUBJ.NAME)


if __name__ == "__main__":
    {"run": run, "eval": evaluate, "report": report}[sys.argv[1]]()
