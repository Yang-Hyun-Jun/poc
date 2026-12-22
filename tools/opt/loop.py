"""닫힌 최적화 루프: 아카이브 → 샘플링 → 그룹별 판정·수정(G1→G4) → 아카이브.

개체 = 수학 명세(spec) + 발문(text) + 정답 + 고정된 핵심 장치(core) + 기록.
그룹 하나를 처리하는 순서: 판정(votes회, 한 번이라도 걸리면 수정 대상) → 수정(직전 상태를 주고, 수정 범위 안에서, 난이도 하락 금지).
별도 확인 단계는 없다. 수정 결과는 다음 판정(다음 그룹 차례, 또는 다음 세대 시작 때의 평가)에서 다시 판정된다.
수치 검증·자동 검사는 아직 넣지 않는다(사용자 결정 2026-12-11).

사용: python3 tools/opt/loop.py <run이름> --seed 시드폴더 --once [--votes 1] [--final-eval]   (기본 운영: 1회, 판정 1번, 최종 판정 없음 — 2026-12-18 결정)
      python3 tools/opt/loop.py <run이름> --seed 시드폴더 --gens 2 --pop 2               (진화, 보류)
"""
import json, sys, random, hashlib, argparse, pathlib, copy, datetime, concurrent.futures as cf
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools/gen")); sys.path.insert(0, str(ROOT / "tools/checklist")); sys.path.insert(0, str(ROOT / "tools"))
from common import llm
import prompts as PR  # 프롬프트 원본: prompts/opt/judge, prompts/opt/fix, prompts/opt/groups/G*/ (언어: PROMPT_LANG=ko|en)
import checklist_v1 as V

ITEMS = [i for i in V.ITEMS if i.get("scope") != "범위밖"]
G1_H = {"H4", "H9", "H10"}
GROUPS = [
    dict(key="G1", name="수학 구조", sel=lambda i: i["cat"] in "BG" or i["id"] in G1_H),
    dict(key="G2", name="교육과정·과목", sel=lambda i: i["cat"] == "A"),
    dict(key="G3", name="조건 설계·사고 과정", sel=lambda i: i["cat"] in "FIJK"),
    dict(key="G4", name="발문·표기", sel=lambda i: i["cat"] in "CDELM" or (i["cat"] == "H" and i["id"] not in G1_H)),
]
for g in GROUPS: g["items"] = [i for i in ITEMS if g["sel"](i)]
PRI_W = {"상": 3, "중": 2, "하": 1, "": 1}
LEVEL = {i["id"]: i for i in ITEMS}


def h(*xs): return hashlib.sha1("\x00".join(xs).encode()).hexdigest()[:12]
def view_vars(ind):
    """prompts/opt/draft_view 의 입력 데이터."""
    return dict(subject=ind["subject"], slot=ind["slot"], core="\n".join(f"- {c}" for c in ind["core"]),
                spec=ind["spec"], text=ind["text"], answer=ind["answer"])
def fmt(items):
    return "\n".join(f"- **{i['id']}** ({'하드' if i['level'] == 'H' else '소프트·' + i['pri']}) [적용: {i['applies']}] {i['q']}\n"
                     f"  - 통과: {i['pass_']}\n  - 위반: {i['fail']}" for i in items)


# 판정·수정 프롬프트: prompts/opt/judge, prompts/opt/fix. 그룹 이름·수정 범위·추가 지시: prompts/opt/groups/G1~G4/

class Run:
    def __init__(s, name, votes):
        s.dir = ROOT / "data/processed/killer/opt" / name; s.dir.mkdir(parents=True, exist_ok=True)
        s.votes = votes; s.cost = 0.0; s.calls = s.dir / "calls"; s.calls.mkdir(exist_ok=True)
        s.arch = s.dir / "archive.jsonl"

    def call(s, tag, prompt):
        obj, cost, txt = llm(prompt); s.cost += cost
        (s.calls / f"{tag}.json").write_text(json.dumps({"prompt": prompt, "out": obj, "cost": cost}, ensure_ascii=False, indent=1))
        return obj

    # ── 판정 ──
    def judge(s, ind, g, tag, items=None, votes=None):
        items = items or g["items"]; votes = votes or s.votes
        p = PR.render("opt/judge", group=g["key"], items=fmt(items), **view_vars(ind))
        with cf.ThreadPoolExecutor(votes) as ex:
            outs = list(ex.map(lambda k: s.call(f"{tag}_v{k}", p), range(votes)))
        flags = {}
        for o in outs:
            for x in o.get("판정", []):
                if x.get("결과") in ("위반", "경계") and x["c"] in LEVEL:
                    old = flags.get(x["c"])
                    if not old or (old["결과"] == "경계" and x["결과"] == "위반"): flags[x["c"]] = x
        return sorted(flags.values(), key=lambda x: (LEVEL[x["c"]]["level"] != "H", x["c"]))

    # ── 그룹 하나 처리: 판정 → 수정 (확인 단계 없음. 다음 판정이 곧 확인) ──
    def step(s, ind, gi, tag):
        g = GROUPS[gi]; key = h(g["key"], ind["spec"], ind["text"])
        cached = ind.setdefault("judg", {}).get(g["key"])
        flags = cached["flags"] if cached and cached["h"] == key else s.judge(ind, g, f"{tag}_{g['key']}_judge")
        ind["judg"][g["key"]] = {"h": key, "flags": flags}
        if not flags: return ind, {"group": g["key"], "flags": 0, "result": "통과"}
        fl = "\n".join(f"- [{x['c']} {LEVEL[x['c']]['level']} {x['결과']}] {LEVEL[x['c']]['q']}\n  근거: {x.get('근거', '')}\n  제안: {x.get('수정제안', '')}" for x in flags)
        o = s.call(f"{tag}_{g['key']}_fix", PR.render("opt/fix", group=g["key"], flags=fl, **view_vars(ind)))
        new = copy.deepcopy(ind)
        new["text"] = o.get("text", ind["text"])
        if g["key"] != "G4": new["spec"] = o.get("spec", ind["spec"]); new["answer"] = str(o.get("answer", ind["answer"]))
        new["log"] = ind["log"] + [{"group": g["key"], "flags": [(x["c"], x["결과"]) for x in flags], "changes": o.get("changes", []),
                                     "unresolved": o.get("unresolved", []), "난이도영향": o.get("난이도영향", "")}]
        return new, {"group": g["key"], "flags": len(flags), "result": "수정"}

    def child(s, parent, gen, idx):
        """부모 → G1~G4 판정·수정 → 자식. 자식의 판정(적합도)은 다음 세대 시작 때 evaluate()에서 한다."""
        ind = copy.deepcopy(parent); ind["parent"] = parent["id"]; ind["gen"] = gen; ind["id"] = f"g{gen}-{idx}"
        trace = []
        for gi in range(len(GROUPS)):
            ind, t = s.step(ind, gi, ind["id"]); trace.append(t); print(ind["id"], t, flush=True)
        ind["trace"] = trace; ind.pop("fit", None); return ind

    def evaluate(s, ind, votes=None):
        """판정 결과가 없거나 낡은 그룹만 판정해 적합도를 매긴다. 이 결과는 부모로 뽑혔을 때 첫 판정으로 재사용된다."""
        todo = [g for g in GROUPS if ind.setdefault("judg", {}).get(g["key"], {}).get("h") != h(g["key"], ind["spec"], ind["text"])]
        with cf.ThreadPoolExecutor(max(1, len(todo))) as ex:
            res = list(ex.map(lambda g: s.judge(ind, g, f"{ind['id']}_eval_{g['key']}", votes=votes), todo))
        for g, fl in zip(todo, res): ind["judg"][g["key"]] = {"h": h(g["key"], ind["spec"], ind["text"]), "flags": fl}
        ind["fit"] = fitness(ind); return ind

    def save(s, ind):
        with open(s.arch, "a") as f: f.write(json.dumps(ind, ensure_ascii=False) + "\n")

    def load(s): return [json.loads(l) for l in open(s.arch)] if s.arch.exists() else []


def fitness(ind):
    """작을수록 좋다: (하드 위반, 하드 경계, 소프트 가중 점수)."""
    fl = [x for g in ind.get("judg", {}).values() for x in g["flags"]]
    hv = sum(1 for x in fl if LEVEL[x["c"]]["level"] == "H" and x["결과"] == "위반")
    hb = sum(1 for x in fl if LEVEL[x["c"]]["level"] == "H" and x["결과"] == "경계")
    sw = sum(PRI_W[LEVEL[x["c"]]["pri"]] * (1 if x["결과"] == "위반" else 0.5) for x in fl if LEVEL[x["c"]]["level"] == "S")
    return [hv, hb, sw]


def sample(arch, k, rng):
    """토너먼트(크기 2): 적합도가 좋은 개체를 부모로. 같은 부모 중복 허용."""
    out = []
    for _ in range(k):
        a, b = rng.choice(arch), rng.choice(arch); out.append(min(a, b, key=lambda x: x.get("fit", [99, 99, 999])))
    return out


def once(R, seed_path, final_votes, final_eval=False):
    """1회 모드(기본 운영): 드래프트마다 G1 판정→수정 → … → G4 판정→수정. 미리 판정하지 않는다.
    최종 판정은 기본으로 하지 않는다(결과로 고치지 않으므로, 2026-12-18 결정). 설정 비교용으로만 --final-eval."""
    sp = pathlib.Path(seed_path)
    seeds = [json.load(open(f)) for f in (sorted(sp.glob("seed_*.json")) if sp.is_dir() else [sp])]
    def one(sd):
        sd = copy.deepcopy(sd); sd.setdefault("log", []); sd["judg"] = {}
        ind = copy.deepcopy(sd); ind["id"] = sd["id"].replace("-g0", "") + "-final"; ind["parent"] = sd["id"]
        trace = []
        for gi in range(len(GROUPS)):
            ind, t = R.step(ind, gi, ind["id"]); trace.append(t); print(ind["id"], t, flush=True)
        ind["trace"] = trace
        if final_eval: R.evaluate(ind, votes=final_votes)
        return sd, ind
    with cf.ThreadPoolExecutor(min(6, len(seeds))) as ex:
        pairs = list(ex.map(one, seeds))
    out = [{"before": b, "after": a} for b, a in pairs]
    (R.dir / "once.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
    for b, a in pairs: print("DONE", a["id"], "fit", a.get("fit", "-"), flush=True)
    print(f"cost ${R.cost:.2f}", flush=True)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("run"); ap.add_argument("--seed"); ap.add_argument("--gens", type=int, default=1)
    ap.add_argument("--pop", type=int, default=1); ap.add_argument("--votes", type=int, default=1)
    ap.add_argument("--once", action="store_true"); ap.add_argument("--final-votes", type=int, default=1)
    ap.add_argument("--final-eval", action="store_true", help="마지막에 그룹별 재판정 점수를 남긴다(비교용)"); a = ap.parse_args()
    R = Run(a.run, a.votes)
    if a.once:
        once(R, a.seed, a.final_votes, a.final_eval); (R.dir / "meta.json").write_text(json.dumps({"cost": R.cost, "mode": "once"})); return
    rng = random.Random(0); arch = R.load()
    if not arch:
        sp = pathlib.Path(a.seed)   # 시드 파일 하나 또는 시드 폴더(seed_*.json 전부 = 초기 개체 K개)
        arch = [json.load(open(f)) for f in (sorted(sp.glob("seed_*.json")) if sp.is_dir() else [sp])]
    g0 = max(x["gen"] for x in arch)
    for gen in range(g0 + 1, g0 + 1 + a.gens):
        new = [x for x in arch if "fit" not in x]          # 지난 세대 자식(또는 시드): 여기서 판정 = 확인
        with cf.ThreadPoolExecutor(min(6, max(1, len(new)))) as ex: list(ex.map(R.evaluate, new))
        for x in new: R.save(x); print("EVAL", x["id"], x["fit"], flush=True)
        parents = sample(arch, a.pop, rng)
        with cf.ThreadPoolExecutor(a.pop) as ex:
            kids = list(ex.map(lambda t: R.child(t[1], gen, t[0]), enumerate(parents)))
        arch += kids
        print(f"gen {gen} done, cost ${R.cost:.2f}", flush=True)
    new = [x for x in arch if "fit" not in x]
    with cf.ThreadPoolExecutor(min(6, max(1, len(new)))) as ex: list(ex.map(R.evaluate, new))
    for x in new: R.save(x); print("EVAL", x["id"], x["fit"], flush=True)
    best = min(arch, key=lambda x: x["fit"]); print("best", best["id"], best["fit"], flush=True)
    (R.dir / "meta.json").write_text(json.dumps({"cost": R.cost, "at": datetime.datetime.now().isoformat()}, ensure_ascii=False))


if __name__ == "__main__":
    main()
