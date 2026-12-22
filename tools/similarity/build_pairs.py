"""논리 유사도 판정용 쌍 생성.
- items.jsonl: 판정 대상 항목(파생 대상 전부, 숨은 조건 중 보기 ㄱㄴㄷ 제외)
- all_pairs.jsonl: 서로 다른 문항 사이 같은 종류의 모든 쌍 (항목 id만)
- gold_pairs.jsonl: docs/similarity_pairs_v0.md 정답 쌍(A/B=유사, C=비유사) + 무작위 쌍 20개
사용: python3 tools/similarity/build_pairs.py
"""
import json, pathlib, random, itertools, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools")); import subjects as SUBJ
SD = SUBJ.SD; OUT = SUBJ.SIM; OUT.mkdir(parents=True, exist_ok=True)
if SUBJ.CODE == "calc1":
    sys.path.insert(0, str(ROOT / "tools/render")); from build_pairs_viewer import PAIRS
else:
    PAIRS = []  # 정답 쌍은 미적분I에만 있다

recs = [json.loads(l) for l in open(SD / "all.jsonl")]
probs = {}
for f_in in SUBJ.inputs():
    for l in open(f_in):
        p = json.loads(l); probs[p["id"]] = p["problem"]

items = {}
for r in recs:
    hid = {h["id"]: h for h in r["hidden_conditions"]}; der = {d["id"]: d for d in r["derived"]}
    for d in r["derived"]:
        items[f"{r['id']}/{d['id']}"] = dict(key=f"{r['id']}/{d['id']}", pid=r["id"], 종류="파생 대상", 원문=d["원문"], 해석된꼴=d["해석된꼴"], 사슬=d["사슬"],
            연결=[f"{h['id']}: {h['원문']}" for h in r["hidden_conditions"] if d["id"] in (h.get("대상") or [])])
    for h in r["hidden_conditions"]:
        if h.get("조건번호") in ("ㄱ", "ㄴ", "ㄷ"): continue
        items[f"{r['id']}/{h['id']}"] = dict(key=f"{r['id']}/{h['id']}", pid=r["id"], 종류="숨은 조건", 원문=h["원문"], 해석된꼴=h["해석된꼴"], 사슬=h["사슬"],
            연결=[f"{i}: {der[i]['원문']}" for i in (h.get("대상") or []) if i in der])
with open(OUT / "items.jsonl", "w") as f:
    for it in items.values(): f.write(json.dumps({**it, "문항": probs[it["pid"]]}, ensure_ascii=False) + "\n")

pairs = []
for kind in ("파생 대상", "숨은 조건"):
    ks = [k for k, v in items.items() if v["종류"] == kind]
    for a, b in itertools.combinations(ks, 2):
        if items[a]["pid"] != items[b]["pid"]: pairs.append((kind, a, b))
with open(OUT / "all_pairs.jsonl", "w") as f:
    for n, (kind, a, b) in enumerate(pairs): f.write(json.dumps({"pair_id": f"P{n:05d}", "종류": kind, "X": a, "Y": b}, ensure_ascii=False) + "\n")

gold = []
for no, cls, kind, its, *_ in PAIRS:
    keys = [f"{p}/{i}" for p, i in its]
    for a, b in itertools.combinations(keys, 2):
        gold.append({"pair_id": f"G-{no}-{len(gold)}", "종류": items[a]["종류"], "X": a, "Y": b, "gold": cls})
gk = {frozenset((g["X"], g["Y"])) for g in gold}
random.seed(0)
for kind, a, b in random.sample(pairs, 40):
    if frozenset((a, b)) in gk: continue
    gold.append({"pair_id": f"R-{len(gold)}", "종류": kind, "X": a, "Y": b, "gold": "R"})
    if sum(g["gold"] == "R" for g in gold) == 20: break
with open(OUT / "gold_pairs.jsonl", "w") as f:
    for g in gold: f.write(json.dumps(g, ensure_ascii=False) + "\n")
from collections import Counter
print("items", Counter(v["종류"] for v in items.values()), "pairs", Counter(p[0] for p in pairs), "gold", Counter(g["gold"] for g in gold))
