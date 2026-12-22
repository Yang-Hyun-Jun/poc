"""논리 유사도 전체 판정 러너 (claude CLI headless).

항목을 종류별로 크기 G의 그룹으로 나누고, 그룹 쌍(타일)마다 한 번 호출한다.
항목 본문은 타일마다 한 번만 넣고, 쌍 목록은 항목 번호로 참조한다.
결과: similarity/full/tile_<kind>_<i>_<j>.jsonl (이미 있으면 건너뜀 → 재실행 시 이어서 진행)

사용:
  python3 tools/similarity/run_judge.py plan                 # 타일 수, 쌍 수 출력
  python3 tools/similarity/run_judge.py run [--limit N] [-P 6] [--model opus]
  python3 tools/similarity/run_judge.py merge                # full/judgments.jsonl 로 합치고 누락 쌍 보고
  --subset subset50.json  : 문항 부분집합만 (결과는 similarity/full_subset50/)
"""
import json, pathlib, random, subprocess, sys, argparse, itertools, concurrent.futures as cf

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools")); import subjects as SUBJ
import prompts as PR  # 판정 기준 v1.1(과목 공통): prompts/db/judge (언어: PROMPT_LANG=ko|en)
SIM = SUBJ.SIM
G = 8
_sub = next((sys.argv[i + 1] for i, a in enumerate(sys.argv) if a == "--subset"), None)
SUBSET = set(json.load(open(SIM / _sub))) if _sub else None
FULL = SIM / ("full" if not _sub else "full_" + pathlib.Path(_sub).stem); FULL.mkdir(exist_ok=True)

items = {json.loads(l)["key"]: json.loads(l) for l in open(SIM / "items.jsonl")}
if SUBSET: items = {k: v for k, v in items.items() if v["pid"] in SUBSET}
pairs = [p for p in map(json.loads, open(SIM / "all_pairs.jsonl")) if p["X"] in items and p["Y"] in items]
pair_of = {frozenset((p["X"], p["Y"])): p for p in pairs}
KINDS = {"파생 대상": "D", "숨은 조건": "H"}


def tiles():
    out = []
    for kind, tag in KINDS.items():
        keys = sorted(k for k, v in items.items() if v["종류"] == kind)
        groups = [keys[i:i + G] for i in range(0, len(keys), G)]
        for i, j in itertools.combinations_with_replacement(range(len(groups)), 2):
            ps = []
            for a in groups[i]:
                for b in groups[j]:
                    if i == j and a >= b: continue
                    p = pair_of.get(frozenset((a, b)))
                    if p: ps.append(p)
            if ps: out.append((f"{tag}_{i:02d}_{j:02d}", kind, ps))
    return out


def build_vars(kind, ps, seed):
    """prompts/db/judge 의 입력 데이터. 항목 순서와 쌍 순서·X/Y 방향을 seed로 섞는다."""
    rnd = random.Random(seed)
    keys = sorted({k for p in ps for k in (p["X"], p["Y"])})
    rnd.shuffle(keys)
    num = {k: f"I{n + 1}" for n, k in enumerate(keys)}
    blocks = []
    for k in keys:
        it = items[k]
        blocks.append(json.dumps({"항목": num[k], "문항": it["문항"], "원문": it["원문"], "해석된꼴": it["해석된꼴"],
                                  "사슬": it["사슬"], "연결": it["연결"]}, ensure_ascii=False))
    plist = []
    for p in rnd.sample(ps, len(ps)):
        x, y = (p["X"], p["Y"]) if rnd.random() < .5 else (p["Y"], p["X"])
        plist.append(json.dumps({"pair_id": p["pair_id"], "종류": kind, "X": num[x], "Y": num[y]}, ensure_ascii=False))
    return {"items": "\n".join(blocks), "pairs": "\n".join(plist), "n": len(plist)}


def build_prompt(kind, ps, seed):
    return PR.render("db/judge", **build_vars(kind, ps, seed))


def run_tile(t, model):
    name, kind, ps = t
    out = FULL / f"tile_{name}.jsonl"
    if out.exists(): return name, "skip", 0.0
    prompt = build_prompt(kind, ps, seed=name)
    r = subprocess.run(["claude", "-p", "--model", model, "--output-format", "json", "--tools", ""],
                       input=prompt, capture_output=True, text=True, cwd="/private/tmp", timeout=1800)
    try:
        res = json.loads(r.stdout)
    except Exception:
        return name, f"bad stdout: {r.stdout[:200]} {r.stderr[:200]}", 0.0
    want = {p["pair_id"] for p in ps}; got = []
    for line in res.get("result", "").splitlines():
        line = line.strip().strip("`")
        if not line.startswith("{"): continue
        try:
            o = json.loads(line)
        except Exception:
            continue
        if o.get("pair_id") in want: got.append(o)
    cost = res.get("total_cost_usd", 0.0)
    if len({o["pair_id"] for o in got}) < len(want):
        (FULL / f"partial_{name}.jsonl").write_text("\n".join(json.dumps(o, ensure_ascii=False) for o in got))
        return name, f"partial {len(got)}/{len(want)}", cost
    out.write_text("\n".join(json.dumps(o, ensure_ascii=False) for o in got) + "\n")
    return name, f"ok {len(got)}", cost


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("cmd"); ap.add_argument("--limit", type=int)
    ap.add_argument("-P", type=int, default=6); ap.add_argument("--model", default="opus"); ap.add_argument("--only"); ap.add_argument("--subset")
    a = ap.parse_args(); T = tiles()
    if a.cmd == "plan":
        print(len(T), "tiles,", sum(len(t[2]) for t in T), "pairs"); return
    if a.cmd == "run":
        todo = [t for t in T if not (FULL / f"tile_{t[0]}.jsonl").exists()]
        if a.only: todo = [t for t in todo if t[0] == a.only]
        if a.limit: todo = todo[:a.limit]
        total = 0.0
        with cf.ThreadPoolExecutor(a.P) as ex:
            for name, st, c in ex.map(lambda t: run_tile(t, a.model), todo):
                total += c; print(name, st, f"${c:.2f}", f"total ${total:.2f}", flush=True)
        return
    if a.cmd == "merge":
        allj = {}
        for f in sorted(FULL.glob("tile_*.jsonl")):
            for l in open(f):
                if l.strip(): o = json.loads(l); allj[o["pair_id"]] = o
        miss = [p["pair_id"] for p in pairs if p["pair_id"] not in allj]
        with open(FULL / "judgments.jsonl", "w") as f:
            for p in pairs:
                if p["pair_id"] in allj: f.write(json.dumps({**p, **allj[p["pair_id"]]}, ensure_ascii=False) + "\n")
        print("judged", len(allj), "missing", len(miss))


if __name__ == "__main__":
    main()
