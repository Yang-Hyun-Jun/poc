"""완성 문항 평가(맥락 없는 별도 Opus 호출): 베이스와 겉보기 여섯 축 대조 + 발문만 주고 풀기.

python3 tools/agent/evaluate.py <출력 jsonl> <이름=seed.json 경로>... [--base-solve]
"""
import json, sys, os, time, pathlib, concurrent.futures as cf
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "tools/gen")]
import prompts as PR
from common import llm, base_pack

SURF = """당신은 수능 수학 문항 검토 위원이다. 아래 '새 문항'이 '베이스 문항'과 겉보기가 닮았는지, 논리는 같은지 판정한다.

{surface}

## 베이스 문항
{base}

## 새 문항
{new}

축마다 닮았는지 판정하고 근거를 적는다. 마지막으로 베이스를 풀어 본 학생이 새 문항을 처음 읽고 "그 문제와 비슷하다"고 느낄지 1~5로 매긴다(1 = 전혀 아님, 5 = 바로 떠오름). 논리(렌즈·노출 성질)가 베이스와 같은지도 판정한다.
출력: ```json {{"축": [{{"축": "소재 함수", "닮음": false, "근거": "..."}}, ...6개], "첫인상_유사": 1, "논리_같음": true, "논리_근거": "..."}} ```"""

SOLVE = """다음 수능 수학 문항을 풀어라. 풀이를 단계별로 쓰고, 경우를 나눈 곳과 각 조건을 어디에 썼는지 밝힌다. 마지막에 정답을 쓴다.

{new}

풀이를 마친 뒤 다음을 평가한다.
- 핵심 난관: 풀이에서 가장 어려웠던 단계 1~3개
- 지름길: 조건을 해석하지 않고 숫자 대입이나 짐작으로 답에 가까이 갈 수 있는가
- 난이도: 1~5 (5 = 수능 30번 최고난도 수준)
- 결함: 문항이 성립하지 않거나 답이 하나로 정해지지 않거나 표현이 모호한 곳
출력: ```json {{"answer": "...", "steps": 0, "핵심_난관": ["..."], "지름길": "...", "난이도": 1, "결함": ["..."]}} ```"""

out = sys.argv[1]; items = [x.split("=", 1) for x in sys.argv[2:] if "=" in x]
surface = PR.render("common/surface")
jobs = []
for name, path in items:
    s = json.load(open(path)); base = s.get("_base") or name.split("@")[1]
    bp = base_pack(base)
    jobs += [(name, "surface", SURF.format(surface=surface, base=bp["problem"], new=s["text"]), s["answer"]),
             (name, "solve", SOLVE.format(new=s["text"]), s["answer"])]
if "--base-solve" in sys.argv:
    for b in sorted({n.split("@")[1] for n, _ in items}):
        bp = base_pack(b); jobs.append((f"BASE@{b}", "solve", SOLVE.format(new=bp["problem"]), None))

def run(j):
    t = time.time(); o, c, _ = llm(j[2])
    return {"name": j[0], "kind": j[1], "answer_key": j[3], "out": o, "cost": c, "secs": round(time.time() - t)}
with cf.ThreadPoolExecutor(6) as ex, open(out, "a") as f:
    for r in ex.map(run, jobs):
        f.write(json.dumps(r, ensure_ascii=False) + "\n"); f.flush()
        print(r["name"], r["kind"], r["secs"], "s", f"${r['cost']:.2f}", flush=True)
