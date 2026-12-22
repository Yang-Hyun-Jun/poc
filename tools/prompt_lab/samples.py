"""프롬프트 실험실의 입력 데이터(샘플)를 실제 실행 기록에서 만든다.

샘플 = 어떤 프롬프트가 그때 받은 변수 값 전부 + 그때 LLM이 낸 답변.
파이프라인과 같은 함수(base_pack, derived_vars, sum_batches 등)로 변수를 다시 만든다.

사용 (과목마다 따로):
  SUBJECT=calc2 python3 tools/prompt_lab/samples.py             # 이 과목의 DB 단계 + pool/opt 실행 전부
  SUBJECT=calc2 python3 tools/prompt_lab/samples.py db
  SUBJECT=calc2 python3 tools/prompt_lab/samples.py pool calc2_r1
  SUBJECT=calc1 python3 tools/prompt_lab/samples.py opt r4_once
결과: data/processed/killer/prompt_lab/samples/<프롬프트 이름>.json  (같은 id는 덮어쓴다)
"""
import sys, json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parents[2]
for d in ("tools", "tools/gen", "tools/opt", "tools/similarity", "tools/schema", "tools/checklist"): sys.path.insert(0, str(ROOT / d))
import subjects as SUBJ
import prompts as PR

K = ROOT / "data/processed/killer"
OUT = K / "prompt_lab/samples"
J = lambda o: json.dumps(o, ensure_ascii=False, indent=0)
BUF = {}
N_DB = 3  # DB 단계는 단계마다 앞쪽 몇 개만


def add(name, sid, label, vals, original, source):
    BUF.setdefault(name, {})[sid] = {"id": sid, "label": label, "subject": SUBJ.CODE, "vars": vals, "original": original, "source": source}


def flush():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, new in BUF.items():
        f = OUT / (name.replace("/", "__") + ".json")
        old = {x["id"]: x for x in json.loads(f.read_text())} if f.exists() else {}
        old.update(new)
        f.write_text(json.dumps(list(old.values()), ensure_ascii=False))
        print(name, "+", len(new), "→", len(old))


def jl(p): return [json.loads(l) for l in open(p) if l.strip()] if p.exists() else None


# ───────── DB ─────────
def db():
    import extract, hybrid
    HP = SUBJ.SIM / "hybrid/parts"; c = SUBJ.CODE
    xs = [json.loads(l) for f in SUBJ.inputs() for l in open(f)]
    for x in xs[-N_DB:]:
        part = SUBJ.SD / "parts" / f"{x['id']}.json"
        add("db/extract", f"{c}:{x['id']}", f"{SUBJ.NAME} {x['id']}",
            {"schema_doc": (ROOT / "docs/atom_schema.md").read_text().split("\n## 부록 B")[0].rstrip() + "\n", "examples_doc": (ROOT / "docs/atom_examples_calc2_extract.md").read_text(),
             "problem": json.dumps(x, ensure_ascii=False, indent=1)},
            json.loads(part.read_text()) if part.exists() else None, f"{SUBJ.SD.name}/parts/{x['id']}.json")
    for name, ks, v in hybrid.sum_batches()[:N_DB]:
        add("db/summarize", f"{c}:{name}", f"{SUBJ.NAME} {name} (항목 {len(ks)}개)", v, jl(HP / f"{name}.jsonl"), f"hybrid/parts/{name}.jsonl")
    rb = hybrid.ret_batches()
    for name, qs, v in [b for b in rb if "_D_" in b[0]][:2] + [b for b in rb if "_H_" in b[0]][:2]:
        add("db/retrieve", f"{c}:{name}", f"{SUBJ.NAME} {name} (질의 {len(qs)}개)", v, jl(HP / f"{name}.jsonl"), f"hybrid/parts/{name}.jsonl")
    jb = hybrid.judge_batches()
    for name, ids, v in [b for b in jb if b[0].endswith("_D")][:2] + [b for b in jb if b[0].endswith("_H")][:2]:
        add("db/judge", f"{c}:{name}", f"{SUBJ.NAME} {name} (쌍 {len(ids)}개)", v, jl(HP / f"{name}.jsonl"), f"hybrid/parts/{name}.jsonl")


# ───────── 드래프트 ①~⑤ ─────────
def pool_run(run):
    import pool
    from common import base_pack
    P = K / "pool" / run; c = SUBJ.CODE
    for f in sorted(P.glob("1_derived_*.json")):
        if f.name == "1_derived_pool.json" or f.suffix != ".json": continue
        d = json.loads(f.read_text()); base = d["base"]; L = d["log"]; V = pool.derived_vars(base_pack(base))
        src = f"pool/{run}/{f.name}"; tag = f"{run} · {base}"
        r0 = L[0]
        add("draft/1_ideas", f"{run}:{base}", tag, {**V, "n": pool.N_IDEAS}, {"ideas": r0["ideas"]}, src)
        add("draft/1_select", f"{run}:{base}", tag, {**V, "k": pool.K_D, "ideas": J(r0["ideas"])}, {"selected": r0["selected"]}, src)
        pick = {str(x["iid"]) for x in r0["selected"]}
        add("draft/1_elab", f"{run}:{base}", tag, {**V, "ideas": J([i for i in r0["ideas"] if str(i["iid"]) in pick])}, {"candidates": r0["candidates"]}, src)
        for r in range(1, len(L)):
            prev = L[r - 1]["candidates"]
            add("draft/1_critic", f"{run}:{base}:r{r}", f"{tag} · 라운드 {r}", {**V, "cands": J(prev)}, {"reviews": L[r]["reviews"]}, src)
            add("draft/1_revise", f"{run}:{base}:r{r}", f"{tag} · 라운드 {r}", {**V, "k": pool.K_D, "cands": J(prev), "reviews": J(L[r]["reviews"])},
                {"candidates": L[r]["candidates"]}, src)
    u = P / "2_unknown.json"; D = P / "1_derived_pool.json"
    if u.exists() and D.exists():
        U = json.loads(u.read_text()); DD = json.loads(D.read_text())["selected"]
        for base in sorted({x["base"] for x in U.values()}):
            ds = [{"did": d["eid"], **{k: d.get(k) for k in ("원문", "해석된꼴", "사슬", "렌즈", "노출성질", "요구_미지대상")}} for d in DD if d["eid"].startswith(base + "#")]
            add("draft/2_unknown", f"{run}:{base}", f"{run} · {base}", {"derived": J(ds)},
                {"_주의": "저장된 것은 답변을 가공한 결과다(파생대상 재정의가 반영됨)", "results": [v for v in U.values() if v["base"] == base]}, f"pool/{run}/2_unknown.json")
    HPOOL = json.loads((P / "3_hidden_pool.json").read_text()) if (P / "3_hidden_pool.json").exists() else {}
    for f in sorted(P.glob("3_hidden_*.json")):
        if f.name == "3_hidden_pool.json": continue
        h = json.loads(f.read_text()); combo = h["combo"]; L = h["log"]; cid = combo["cid"]
        V = pool.hidden_vars(base_pack(combo["base"]), combo); src = f"pool/{run}/{f.name}"; tag = f"{run} · {cid}"
        add("draft/3_gen", f"{run}:{cid}", tag, {**V, "k": pool.K_H}, {"candidates": L[0]["candidates"]}, src)
        for r in range(1, len(L)):
            prev = L[r - 1]["candidates"]
            add("draft/3_critic", f"{run}:{cid}:r{r}", f"{tag} · 라운드 {r}", {**V, "cands": J(prev)}, {"reviews": L[r]["reviews"]}, src)
            add("draft/3_revise", f"{run}:{cid}:r{r}", f"{tag} · 라운드 {r}", {**V, "k": pool.K_H, "cands": J(prev), "reviews": J(L[r]["reviews"])},
                {"candidates": L[r]["candidates"]}, src)
        if cid in HPOOL:
            strip = lambda c: {("eid" if k == "hid" else k): v for k, v in c.items() if k not in ("cid", "가까운_기출", "낯선_지점", "출처", "이식_원본", "score")}
            cands = HPOOL[cid]["all"]
            add("draft/3_eval", f"{run}:{cid}", tag, {**V, "cands": J([strip(c) for c in cands])},
                {"scores": [c.get("score") for c in cands]}, f"pool/{run}/3_hidden_pool.json")
    pr = P / "4_pairs.json"
    if pr.exists():
        for p in json.loads(pr.read_text())["all"]:
            sf = P / "seeds" / f"seed_{p['pid']}.json"
            if not sf.exists(): continue
            sd = json.loads(sf.read_text())
            pair = {"미지대상": p["combo"]["미지대상"], "자유도_합": p["combo"]["자유도_합"], "파생대상": p["combo"]["파생대상"],
                    "렌즈_작동": p["combo"]["렌즈_작동"], "숨은조건": p["hidden"]}
            add("draft/5_assemble", f"{run}:{p['pid']}", f"{run} · {p['pid']}", {"pair": J(pair), "slot": sd["slot"]},
                {k: sd.get(k) for k in ("core", "spec", "text", "answer")} | {"우려": sd.get("origin", {}).get("우려", [])}, f"pool/{run}/seeds/{sf.name}")


# ───────── 닫힌 최적화 ─────────
def opt_run(run):
    import loop
    D = K / "opt" / run; C = D / "calls"
    once = json.loads((D / "once.json").read_text()) if (D / "once.json").exists() else []
    between = lambda t, a, b: t[t.index(a) + len(a):t.index(b, t.index(a) + len(a))]
    for pair in once:
        st = json.loads(json.dumps(pair["before"])); tag = pair["after"]["id"]
        for g in loop.GROUPS:
            G = g["key"]; jv = sorted(C.glob(f"{tag}_{G}_judge_v*.json"))
            if not jv: continue
            j0 = json.loads(jv[0].read_text()); items = between(j0["prompt"], "# 판정 항목\n", "\n\n# 드래프트")
            vv = {"group": G, "items": items, **loop.view_vars(st)}
            ok = PR.render("opt/judge", lang="ko", **vv).split() == j0["prompt"].split()
            add("opt/judge", f"{run}:{tag}:{G}", f"{run} · {tag.replace('-final', '')} · {G} {g['name']}", vv,
                {f"v{n}": json.loads(f.read_text())["out"] for n, f in enumerate(jv)} | ({} if ok else {"_주의": "재구성한 입력이 당시 프롬프트와 다르다"}),
                f"opt/{run}/calls/{jv[0].name}")
            fx = C / f"{tag}_{G}_fix.json"
            if fx.exists():
                f0 = json.loads(fx.read_text()); flags = between(f0["prompt"], "판정에서 걸린 항목\n", "\n\n출력:")
                fv = {"group": G, "flags": flags, **loop.view_vars(st)}
                add("opt/fix", f"{run}:{tag}:{G}", f"{run} · {tag.replace('-final', '')} · {G} {g['name']}", fv, f0["out"], f"opt/{run}/calls/{fx.name}")
                o = f0["out"]; st["text"] = o.get("text", st["text"])
                if G != "G4": st["spec"] = o.get("spec", st["spec"]); st["answer"] = str(o.get("answer", st["answer"]))


def subject_of_pool(run): return "calc2" if run.startswith("calc2_") else "calc1"
def subject_of_opt(run):
    o = K / "opt" / run / "once.json"
    if not o.exists(): return None
    s = json.loads(o.read_text())[0]["before"]["subject"]
    return next(k for k, v in SUBJ.SUBJECTS.items() if v["name"] == s)


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] == "db": db()
    if not a or a[0] == "pool":
        for r in (a[1:] or [p.name for p in sorted((K / "pool").iterdir()) if p.is_dir() and subject_of_pool(p.name) == SUBJ.CODE]):
            pool_run(r)
    if not a or a[0] == "opt":
        for r in (a[1:] or [p.name for p in sorted((K / "opt").iterdir()) if p.is_dir() and subject_of_opt(p.name) == SUBJ.CODE]):
            opt_run(r)
    flush()
