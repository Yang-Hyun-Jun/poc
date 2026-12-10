"""solve/results_*.jsonl 의 final_answer 를 공식 정답과 비교."""
import json, sys, re, collections
from pathlib import Path
K = Path(sys.argv[1] if len(sys.argv) > 1 else "data/processed/killer")
off = {json.loads(l)["id"]: json.loads(l) for l in (K / "killers.jsonl").read_text().splitlines()}
res = {}
for f in sorted((K / "solve").glob("results_*.jsonl")):
    for l in f.read_text().splitlines():
        if l.strip():
            o = json.loads(l); res[o["id"]] = o
ok, bad, nosol = [], [], []
for i, o in res.items():
    r = off[i]
    try: fa = int(str(o["final_answer"]).strip())
    except Exception: fa = None
    sol = K / "problems" / i.replace(" ", "") / "solution.md"
    if not sol.exists(): nosol.append(i)
    # solution.md 마지막 '정답' 줄도 확인
    tail = sol.read_text() if sol.exists() else ""
    m = re.findall(r"정답\s*([①②③④⑤]|\d+)", tail)
    md = m[-1] if m else None
    md = "①②③④⑤".index(md) + 1 if md and md in "①②③④⑤" else (int(md) if md else None)
    (ok if fa == r["answer"] and md == r["answer"] else bad).append((i, r["answer"], fa, md, o.get("confidence")))
print(f"graded {len(res)}/{len(off)}  correct {len(ok)}  wrong {len(bad)}  missing solution.md {len(nosol)}")
print("by unit correct:", collections.Counter(off[i]['unit'] for i, *_ in ok), "wrong:", collections.Counter(off[i]['unit'] for i, *_ in bad))
for b in bad: print("WRONG", b)
(K / "solve" / "grade.json").write_text(json.dumps({"correct": [x[0] for x in ok], "wrong": [list(x) for x in bad]}, ensure_ascii=False, indent=1))
