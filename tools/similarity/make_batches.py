"""쌍 목록을 판정 입력 배치로 펼친다. pair_id는 중립 id(Q#####)로 바꿔 정답 정보가 새지 않게 한다.
사용: python3 tools/similarity/make_batches.py <pairs.jsonl> <out_prefix> <batch_size>
"""
import json, sys, random, pathlib
src, prefix, bs = sys.argv[1], sys.argv[2], int(sys.argv[3])
D = pathlib.Path(src).parent
items = {json.loads(l)["key"]: json.loads(l) for l in open(D / "items.jsonl")}
pairs = [json.loads(l) for l in open(src)]
random.seed(int(__import__("os").environ.get("SEED","1"))); random.shuffle(pairs)
strip = lambda it: {k: it[k] for k in ("문항", "원문", "해석된꼴", "사슬", "연결")}
idmap = {}
for b in range(0, len(pairs), bs):
    with open(f"{prefix}_{b//bs}.jsonl", "w") as f:
        for p in pairs[b:b+bs]:
            q = f"Q{len(idmap):05d}"; idmap[q] = p["pair_id"]
            x, y = (p["X"], p["Y"]) if random.random() < .5 else (p["Y"], p["X"])
            f.write(json.dumps({"pair_id": q, "종류": p["종류"], "X": strip(items[x]), "Y": strip(items[y])}, ensure_ascii=False) + "\n")
json.dump(idmap, open(f"{prefix}_idmap.json", "w"), ensure_ascii=False)
print(len(pairs), "pairs ->", (len(pairs)+bs-1)//bs, "batches")
