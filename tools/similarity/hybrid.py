"""혼합 방식 유사도 판정: (1) 항목별 논리 요약 → (2) LLM 후보 검색 top-k → (3) 후보 쌍만 v1.1 판정.

사용:
  python3 tools/similarity/hybrid.py summarize      # similarity/hybrid/summaries.jsonl
  python3 tools/similarity/hybrid.py retrieve       # similarity/hybrid/candidates.jsonl
  python3 tools/similarity/hybrid.py judge          # similarity/hybrid/judgments.jsonl
  python3 tools/similarity/hybrid.py check          # 정답 쌍·측정 타일 대비 후보 재현율
각 단계는 결과 조각 파일이 있으면 건너뛴다(재실행 시 이어서).
"""
import json, pathlib, subprocess, sys, random, itertools, concurrent.futures as cf

ROOT = pathlib.Path(__file__).resolve().parents[2]
SIM = ROOT / "data/processed/killer/schema_v03/similarity"
HY = SIM / "hybrid"; (HY / "parts").mkdir(parents=True, exist_ok=True)
MODEL = "opus"; P = 12; K = 12; PASSES = 2

items = {json.loads(l)["key"]: json.loads(l) for l in open(SIM / "items.jsonl")}
pairs = {frozenset((p["X"], p["Y"])): p for p in map(json.loads, open(SIM / "all_pairs.jsonl"))}


def claude(prompt):
    r = subprocess.run(["claude", "-p", "--model", MODEL, "--output-format", "json", "--tools", ""],
                       input=prompt, capture_output=True, text=True, cwd="/private/tmp", timeout=1800)
    res = json.loads(r.stdout)
    out = []
    for line in res.get("result", "").splitlines():
        line = line.strip().strip("`")
        if line.startswith("{"):
            try: out.append(json.loads(line))
            except Exception: pass
    return out, res.get("total_cost_usd", 0.0)


def parallel(jobs):
    """jobs: [(part_name, prompt, validator)] → 조각 파일에 저장, 이미 있으면 건너뜀"""
    todo = [j for j in jobs if not (HY / "parts" / f"{j[0]}.jsonl").exists()]
    tot = 0.0
    def run(j):
        name, prompt, ok = j
        for _ in range(2):
            out, c = claude(prompt)
            if ok(out):
                (HY / "parts" / f"{name}.jsonl").write_text("\n".join(json.dumps(o, ensure_ascii=False) for o in out) + "\n")
                return name, f"ok {len(out)}", c
        return name, f"FAILED {len(out)}", c
    with cf.ThreadPoolExecutor(P) as ex:
        for name, st, c in ex.map(run, todo):
            tot += c; print(name, st, f"${c:.2f}", f"total ${tot:.2f}", flush=True)


def load(prefix):
    out = []
    for f in sorted((HY / "parts").glob(f"{prefix}*.jsonl")):
        out += [json.loads(l) for l in open(f) if l.strip()]
    return out


SUM_PROMPT = """당신은 수능 수학 킬러 문항을 분해한 데이터의 항목마다 **논리 요약**을 쓴다. 이 요약은 다른 문항의 항목과 논리가 같은지 찾는 검색 키로 쓰인다.

- 파생 대상: 미지의 대상 f를 비춰 보여 주는 장치(렌즈)다. 해석하면 무엇으로 환원되는지, 그리고 이 렌즈가 구조적으로 드러낼 수 있는 f의 성질을 쓴다. 성질의 예: 근의 위치, 근의 중복도, 근 간격, 부호 변화점, 극값 위치·높이, 접합점의 값·미분계수, 교차점.
- 숨은 조건: 위장된 언어로 대수적 사실 하나를 말하는 문장이다. 최종적으로 강제하는 대수적 사실(종착 꼴)과, 그것이 제약하는 대상의 성질을 쓴다. 종착 꼴의 예: 중근, 근 집합 포함, 부호 변화 위치, 극값 높이 일치, 접합점 연립, 가지 선택. 거기에 이르는 경로(미분가능성, 극한, 적분 부등식 등)는 쓰지 않는다.
- 원문의 표현, 기호, 구체적인 숫자, 차수는 쓰지 않는다. 추상화한 논리만 쓴다.

출력: 항목마다 JSON 한 줄. 다른 텍스트는 쓰지 않는다.
{"key": "...", "라벨": "렌즈 또는 종착 꼴을 10자 안팎으로", "성질": ["..."], "요약": "1~2문장"}

### 항목
"""

RET_PROMPT = """아래는 수능 수학 킬러 문항에서 뽑은 **{kind}** 항목들의 논리 요약 목록이다 (번호: 라벨 | 성질 | 요약).

**질의** 항목마다, 목록에서 **논리가 가장 가까운** 다른 항목을 최대 {k}개 고른다.
- 논리 기준: 파생 대상이면 같은 렌즈와 같은 노출 성질, 숨은 조건이면 같은 종착 꼴과 같은 잡는 성질이다.
- 표면 표현은 무시한다.
- 같은 문항(번호 앞부분의 문항 id가 같음)의 항목은 고르지 않는다.
- 비슷한 것이 {k}개보다 적으면 적게 고른다. 다만 애매하면 포함한다. 이 단계는 놓치지 않는 것이 목표다.

출력: 질의마다 JSON 한 줄. 다른 텍스트는 쓰지 않는다.
{{"q": "질의 번호", "c": ["후보 번호", ...]}}

### 목록
{lst}

### 질의
{qs}
"""


def summarize():
    keys = list(items)
    jobs = []
    for b in range(0, len(keys), 30):
        ks = keys[b:b + 30]
        body = "\n".join(json.dumps({"key": k, "종류": items[k]["종류"], "문항": items[k]["문항"], "원문": items[k]["원문"],
                                     "해석된꼴": items[k]["해석된꼴"], "사슬": items[k]["사슬"], "연결": items[k]["연결"]},
                                    ensure_ascii=False) for k in ks)
        want = set(ks)
        jobs.append((f"sum_{b // 30:02d}", SUM_PROMPT + body, lambda out, want=want: want <= {o.get("key") for o in out}))
    parallel(jobs)
    S = {o["key"]: o for o in load("sum_") if o.get("key") in items}
    with open(HY / "summaries.jsonl", "w") as f:
        for k in items:
            if k in S: f.write(json.dumps({**S[k], "종류": items[k]["종류"]}, ensure_ascii=False) + "\n")
    print("summaries", len(S), "/", len(items))


def retrieve():
    S = {o["key"]: o for o in map(json.loads, open(HY / "summaries.jsonl"))}
    jobs = []
    for kind, tag in (("파생 대상", "D"), ("숨은 조건", "H")):
        ks0 = [k for k in S if S[k]["종류"] == kind]
        for ps in range(PASSES):
            ks = ks0[:]; random.Random(ps).shuffle(ks)
            lst = "\n".join(f"{k}: {S[k]['라벨']} | {', '.join(S[k].get('성질', []))} | {S[k]['요약']}" for k in ks)
            for b in range(0, len(ks), 26):
                qs = ks[b:b + 26]
                want = set(qs)
                jobs.append((f"ret{K}_p{ps}_{tag}_{b // 26:02d}", RET_PROMPT.format(kind=kind, k=K, lst=lst, qs="\n".join(qs)),
                             lambda out, want=want: want <= {o.get("q") for o in out}))
    parallel(jobs)
    cand = set()
    for o in load(f"ret{K}_"):
        for c in o.get("c", []):
            p = pairs.get(frozenset((o["q"], c)))
            if p: cand.add(p["pair_id"])
    byid = {p["pair_id"]: p for p in pairs.values()}
    with open(HY / "candidates.jsonl", "w") as f:
        for pid in sorted(cand): f.write(json.dumps(byid[pid], ensure_ascii=False) + "\n")
    print("candidate pairs", len(cand))


def judge():
    import importlib.util
    spec = importlib.util.spec_from_file_location("rj", ROOT / "tools/similarity/run_judge.py")
    rj = importlib.util.module_from_spec(spec); spec.loader.exec_module(rj)
    cand = [json.loads(l) for l in open(HY / "candidates.jsonl")]
    jobs = []
    for b in range(0, len(cand), 48):
        ps = cand[b:b + 48]
        kinds = {p["종류"] for p in ps}
        # 종류가 섞이지 않게 나눔
        for kind in kinds:
            sub = [p for p in ps if p["종류"] == kind]
            want = {p["pair_id"] for p in sub}
            jobs.append((f"judge_{b // 48:03d}_{'D' if kind == '파생 대상' else 'H'}", rj.build_prompt(kind, sub, seed=b),
                         lambda out, want=want: want <= {o.get("pair_id") for o in out}))
    parallel(jobs)
    J = {o["pair_id"]: o for o in load("judge_")}
    with open(HY / "judgments.jsonl", "w") as f:
        for p in cand:
            if p["pair_id"] in J: f.write(json.dumps({**p, **J[p["pair_id"]]}, ensure_ascii=False) + "\n")
    print("judged", len(J), "/", len(cand), "similar", sum(1 for o in J.values() if o.get("유사")))


def check():
    cand = {frozenset((p["X"], p["Y"])) for p in map(json.loads, open(HY / "candidates.jsonl"))}
    gold = [json.loads(l) for l in open(SIM / "gold_pairs.jsonl")]
    for cls in "ABC":
        g = [x for x in gold if x["gold"] == cls]
        hit = [x for x in g if frozenset((x["X"], x["Y"])) in cand]
        print(f"정답 {cls}: 후보 포함 {len(hit)}/{len(g)}", [(x["X"], x["Y"]) for x in g if x not in hit])
    t = SIM / "full/tile_H_03_07.jsonl"
    if t.exists():
        byid = {p["pair_id"]: p for p in pairs.values()}
        pos = [o for o in map(json.loads, open(t)) if o["유사"]]
        hit = [o for o in pos if frozenset((byid[o["pair_id"]]["X"], byid[o["pair_id"]]["Y"])) in cand]
        print(f"측정 타일의 유사 판정 쌍: 후보 포함 {len(hit)}/{len(pos)}")


if __name__ == "__main__":
    {"summarize": summarize, "retrieve": retrieve, "judge": judge, "check": check}[sys.argv[1]]()
