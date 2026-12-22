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
sys.path.insert(0, str(ROOT / "tools")); import subjects as SUBJ
import prompts as PR  # 프롬프트 원본: prompts/db/summarize, prompts/db/retrieve (언어: PROMPT_LANG=ko|en)
SIM = SUBJ.SIM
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


def sum_batches():
    """요약 호출 단위: [(조각 이름, 항목 key들, 프롬프트 변수)]. 프롬프트 툴(tools/prompt_lab)도 쓴다."""
    keys = list(items); out = []
    for b in range(0, len(keys), 30):
        ks = keys[b:b + 30]
        body = "\n".join(json.dumps({"key": k, "종류": items[k]["종류"], "문항": items[k]["문항"], "원문": items[k]["원문"],
                                     "해석된꼴": items[k]["해석된꼴"], "사슬": items[k]["사슬"], "연결": items[k]["연결"]},
                                    ensure_ascii=False) for k in ks)
        out.append((f"sum_{b // 30:02d}", ks, {"items": body}))
    return out


def summarize():
    jobs = []
    for name, ks, v in sum_batches():
        want = set(ks)
        jobs.append((name, PR.render("db/summarize", **v), lambda out, want=want: want <= {o.get("key") for o in out}))
    parallel(jobs)
    S = {o["key"]: o for o in load("sum_") if o.get("key") in items}
    with open(HY / "summaries.jsonl", "w") as f:
        for k in items:
            if k in S: f.write(json.dumps({**S[k], "종류": items[k]["종류"]}, ensure_ascii=False) + "\n")
    print("summaries", len(S), "/", len(items))


def ret_batches():
    """후보 검색 호출 단위: [(조각 이름, 질의 key들, 프롬프트 변수)]. 프롬프트 툴(tools/prompt_lab)도 쓴다."""
    S = {o["key"]: o for o in map(json.loads, open(HY / "summaries.jsonl"))}
    out = []
    for kind, tag in (("파생 대상", "D"), ("숨은 조건", "H")):
        ks0 = [k for k in S if S[k]["종류"] == kind]
        for ps in range(PASSES):
            ks = ks0[:]; random.Random(ps).shuffle(ks)
            lst = "\n".join(f"{k}: {S[k]['라벨']} | {', '.join(S[k].get('성질', []))} | {S[k]['요약']}" for k in ks)
            for b in range(0, len(ks), 26):
                qs = ks[b:b + 26]
                out.append((f"ret{K}_p{ps}_{tag}_{b // 26:02d}", qs, {"kind": kind, "k": K, "lst": lst, "qs": "\n".join(qs)}))
    return out


def retrieve():
    jobs = []
    for name, qs, v in ret_batches():
        want = set(qs)
        jobs.append((name, PR.render("db/retrieve", **v), lambda out, want=want: want <= {o.get("q") for o in out}))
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


def _rj():
    import importlib.util
    spec = importlib.util.spec_from_file_location("rj", ROOT / "tools/similarity/run_judge.py")
    rj = importlib.util.module_from_spec(spec); spec.loader.exec_module(rj); return rj


def judge_batches():
    """쌍 판정 호출 단위: [(조각 이름, pair_id들, 프롬프트 변수)]. 종류가 섞이지 않게 나눈다. 프롬프트 툴도 쓴다."""
    rj = _rj(); cand = [json.loads(l) for l in open(HY / "candidates.jsonl")]; out = []
    for b in range(0, len(cand), 48):
        ps = cand[b:b + 48]
        for kind in {p["종류"] for p in ps}:
            sub = [p for p in ps if p["종류"] == kind]
            out.append((f"judge_{b // 48:03d}_{'D' if kind == '파생 대상' else 'H'}", [p["pair_id"] for p in sub], rj.build_vars(kind, sub, seed=b)))
    return out


def judge():
    cand = [json.loads(l) for l in open(HY / "candidates.jsonl")]
    jobs = []
    for name, ids, v in judge_batches():
        want = set(ids)
        jobs.append((name, PR.render("db/judge", **v), lambda out, want=want: want <= {o.get("pair_id") for o in out}))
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
