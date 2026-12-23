"""드래프트 플로우 ①~⑤: 파생 대상 M개 → 각각 숨은 조건 N개 → M×N개 조립 → 진화 시드.

① 파생 대상: 베이스마다 발산(아이디어 → 선택 → 상세화) 후 반복(비평 → 수정) × R → 마지막 후보 6개 전부(채점·거르기 없음)
② 미지 대상: 파생 대상마다 렌즈가 가장 잘 작동하는 미지 대상(실험 2의 A 방식)
③ 숨은 조건: 파생 대상마다 생성 → 반복(비평 → 수정) × R → 블라인드 평가 → 상위 N개(기본 1)
④ 쌍: 파생 대상마다 ③의 상위 N개를 붙인다 → M×N쌍(기본 6). 별도 쌍 평가는 하지 않는다
⑤ 조립: 쌍마다 남은 자유도 → 직접 조건 → 묻는 값 → 풀이 뼈대 → 발문 → 진화 시드(seed_*.json)

모든 단계는 LLM 에이전트(claude CLI) 호출이다. 단계 결과는 run 폴더에 저장되고, 있으면 건너뛴다(재실행 = 이어서 실행).
수치 검증은 아직 넣지 않는다(사용자 결정 2026-12-11).

사용: [SUBJECT=calc2] python3 tools/gen/pool.py <run> [--bases b1,b2,...] [--N 1] [--R 2] [--upto 5]
결과: data/processed/killer/pool/<run>/  (seeds/ 에 진화 시드)
"""
import sys, json, argparse, pathlib, random, concurrent.futures as cf
sys.path.insert(0, __import__("os").path.dirname(__file__))
from common import llm, base_pack, fmt_items, ROOT, SUBJ
from lists import ref_list, excluded  # 기출 전체 목록은 DB가 아니라 <스키마 폴더>/lists/*.md 파일에서 읽는다
import prompts as PR  # 프롬프트 원본: prompts/draft/*.md (언어: PROMPT_LANG=ko|en)

DEFAULT_BASES = ["2026-수능-공통-21"]
J = lambda o: json.dumps(o, ensure_ascii=False, indent=0)
K_D, N_IDEAS, K_H = 6, 20, 6  # ① 파생 대상 후보 수, ① 아이디어 수, ③ 숨은 조건 후보 수
# 기하·운동 대상 금지(사용자 결정 2026-12-12)는 prompts/common/no_geo 로 각 프롬프트 맨 앞에 들어간다.


def derived_vars(bp):
    """① 프롬프트의 입력 데이터 (draft/base_block, draft/all_derived 가 쓴다)."""
    return dict(base=bp["base"], problem=bp["problem"], schema=bp["schema"],
                base_derived=fmt_items(bp["base_derived"], ("원문", "해석된꼴", "요약")),
                linked_derived=fmt_items(bp["linked_derived"], ("원문", "해석된꼴", "요약")),
                base_logic=fmt_items(bp["base_derived"], ("라벨", "요약", "성질")),  # 겉보기(원문·식) 없이 논리만: draft/base_logic
                linked_logic=fmt_items(bp["linked_derived"], ("라벨", "요약", "성질")),
                all_derived=ref_list("파생 대상"))


def hidden_vars(bp, combo):
    """③ 프롬프트의 입력 데이터 (draft/hidden_ctx 가 쓴다)."""
    return dict(base=bp["base"], problem=bp["problem"], unknowns=json.dumps(combo["미지대상"], ensure_ascii=False),
                dof=combo["자유도_합"], derived=json.dumps(combo["파생대상"], ensure_ascii=False, indent=0), lens=combo.get("렌즈_작동"),
                banned_hidden=fmt_items([r for r in bp["banned_hidden"] if not excluded("숨은 조건", r["key"])], ("원문", "해석된꼴")),  # 일반적인 항목은 금지 목록에서도 뺀다
                all_hidden=ref_list("숨은 조건"))


class Pool:
    def __init__(s, run, a):
        s.dir = ROOT / "data/processed/killer/pool" / (run if SUBJ.CODE == "calc1" else f"{SUBJ.CODE}_{run}"); s.dir.mkdir(parents=True, exist_ok=True)
        (s.dir / "seeds").mkdir(exist_ok=True); s.a = a; s.cost = 0.0

    def f(s, name): return s.dir / name
    def get(s, name):
        p = s.f(name); return json.loads(p.read_text()) if p.exists() else None
    def put(s, name, obj): s.f(name).write_text(json.dumps(obj, ensure_ascii=False, indent=1))

    def ask(s, name, **vals):
        o, c, _ = llm(PR.render(name, **vals)); s.cost += c; return o

    # ───────── ① 파생 대상 ─────────
    def derived_base(s, base):
        name = f"1_derived_{base}.json"
        if s.get(name): return s.get(name)
        V = derived_vars(base_pack(base)); log = []
        ideas = s.ask("draft/1_ideas", **V, n=N_IDEAS)["ideas"]
        sel = s.ask("draft/1_select", **V, k=K_D, ideas=J(ideas))["selected"]
        pick = {str(x["iid"]) for x in sel}
        cands = s.ask("draft/1_elab", **V, ideas=J([i for i in ideas if str(i["iid"]) in pick]))["candidates"]
        log.append({"round": 0, "ideas": ideas, "selected": sel, "candidates": cands})
        for r in range(1, s.a.R + 1):
            rv = s.ask("draft/1_critic", **V, cands=J(cands))["reviews"]
            cands = s.ask("draft/1_revise", **V, k=K_D, cands=J(cands), reviews=J(rv))["candidates"]
            log.append({"round": r, "reviews": rv, "candidates": cands}); s.put(name + ".progress", log)
        for n, c in enumerate(cands): c["eid"] = f"{base}#D{n + 1}"
        out = {"base": base, "candidates": cands, "log": log}
        s.put(name, out); return out

    def derived_pool(s):
        """거르지 않는다: 베이스마다 마지막 라운드 후보 전부를 쓴다."""
        name = "1_derived_pool.json"
        if s.get(name): return s.get(name)
        with cf.ThreadPoolExecutor(len(s.a.bases)) as ex:
            per = list(ex.map(s.derived_base, s.a.bases))
        res = {"selected": [c for p in per for c in p["candidates"]]}; s.put(name, res); return res

    # ───────── ② 미지 대상 ─────────
    def unknowns(s, D):
        name = "2_unknown.json"
        if s.get(name): return s.get(name)
        res = {}
        for base in s.a.bases:
            ds = [{"did": d["eid"], **{k: d.get(k) for k in ("원문", "해석된꼴", "사슬", "렌즈", "노출성질", "요구_미지대상")}} for d in D if d["eid"].startswith(base + "#")]
            if not ds: continue
            o = s.ask("draft/2_unknown", derived=J(ds))  # 베이스 문항·베이스 미지 대상은 넣지 않는다(2026-12-22 결정)
            for r in o["results"]:
                d = next((x for x in ds if x["did"] == r["did"]), None)
                if not d: continue
                dd = dict(d)
                if r.get("파생대상_재정의"): dd["원문"] = r["파생대상_재정의"]
                res[r["did"]] = {"cid": r["did"], "base": base, "파생대상": dd, "미지대상": r["미지대상"],
                                 "자유도_합": r.get("자유도_합"), "렌즈_작동": r.get("렌즈_작동")}
        s.put(name, res); return res

    # ───────── ③ 숨은 조건 ─────────
    def hidden_one(s, combo):
        name = f"3_hidden_{combo['cid'].replace('#', '_')}.json"
        if s.get(name): return s.get(name)
        V = hidden_vars(base_pack(combo["base"]), combo); log = []
        cands = s.ask("draft/3_gen", **V, k=K_H)["candidates"]
        log.append({"round": 0, "candidates": cands})
        for r in range(1, s.a.R + 1):
            rv = s.ask("draft/3_critic", **V, cands=J(cands))["reviews"]
            cands = s.ask("draft/3_revise", **V, k=K_H, cands=J(cands), reviews=J(rv))["candidates"]
            log.append({"round": r, "reviews": rv, "candidates": cands}); s.put(name + ".progress", log)
        for n, c in enumerate(cands): c["hid"] = f"{combo['cid']}#H{n + 1}"; c["출처"] = "자체"
        out = {"combo": combo, "candidates": cands, "log": log}; s.put(name, out); return out

    def hidden_pool(s, C):
        name = "3_hidden_pool.json"
        if s.get(name): return s.get(name)
        combos = list(C.values())
        with cf.ThreadPoolExecutor(min(6, len(combos))) as ex:
            H = dict(zip([c["cid"] for c in combos], ex.map(s.hidden_one, combos)))
        res = {}
        def ev(combo):
            cands = H[combo["cid"]]["candidates"]
            strip = lambda c: {("eid" if k == "hid" else k): v for k, v in c.items() if k not in ("cid", "가까운_기출", "낯선_지점", "출처", "이식_원본")}
            V = hidden_vars(base_pack(combo["base"]), combo)
            sc = {x["eid"]: x for x in s.ask("draft/3_eval", **V, cands=J([strip(c) for c in cands]))["scores"]}
            for c in cands: c["score"] = sc.get(c["hid"])
            good = lambda c: c["score"] and c["score"]["성립가능성"] and not c["score"]["논리겹침_금지"] and not c["score"].get("베이스_겉보기")
            val = lambda c: c["score"]["낯섦"] + c["score"]["어울림"] + c["score"]["생각요구"] - c["score"]["표면겹침_DB"]
            return combo["cid"], {"all": cands, "top": sorted([c for c in cands if good(c)], key=lambda c: -val(c))[:s.a.N]}
        with cf.ThreadPoolExecutor(min(6, len(combos))) as ex:
            res = dict(ex.map(ev, combos))
        s.put(name, res); return res

    # ───────── ④ 쌍 만들기: 파생 대상마다 ③의 상위 N개 숨은 조건을 붙인다(별도 평가 없음) ─────────
    def pairs(s, C, HP):
        name = "4_pairs.json"
        if s.get(name): return s.get(name)
        P = []
        for cid, x in HP.items():
            for h in x["top"][:s.a.N]:
                P.append({"pid": f"P{len(P) + 1:02d}", "cid": cid, "hid": h["hid"], "combo": C[cid], "hidden": h, "score": h.get("score")})
        res = {"all": P, "picked": [p["pid"] for p in P]}; s.put(name, res); return res

    # ───────── ⑤ 조립 (prompts/draft/5_assemble) ─────────
    def assemble(s, PRS):
        P = {p["pid"]: p for p in PRS["all"]}
        def one(pid):
            p = P[pid]; fn = s.f(f"seeds/seed_{pid}.json")
            if fn.exists(): return pid
            pair = {"미지대상": p["combo"]["미지대상"], "자유도_합": p["combo"]["자유도_합"], "파생대상": p["combo"]["파생대상"],
                    "렌즈_작동": p["combo"]["렌즈_작동"], "숨은조건": p["hidden"]}
            o = s.ask("draft/5_assemble", pair=J(pair), slot=s.a.slot)
            seed = {"id": f"{pid}-g0", "parent": None, "gen": 0, "subject": SUBJ.NAME, "slot": s.a.slot,
                    "core": o["core"], "spec": o["spec"], "text": o["text"], "answer": str(o["answer"]), "log": [],
                    "origin": {"pid": pid, "cid": p["cid"], "hid": p["hid"], "pair_score": p["score"]}}
            fn.write_text(json.dumps(seed, ensure_ascii=False, indent=1)); return pid
        with cf.ThreadPoolExecutor(min(6, len(PRS["picked"]))) as ex:
            return list(ex.map(one, PRS["picked"]))


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("run")
    ap.add_argument("--bases", default=",".join(DEFAULT_BASES));     ap.add_argument("--N", type=int, default=1); ap.add_argument("--R", type=int, default=2)
    ap.add_argument("--slot", default=SUBJ.S["slot"]); ap.add_argument("--upto", type=int, default=5)
    ap.add_argument("--D", type=int, default=0, help="①의 파생 대상 중 앞 D개만 ②부터 진행한다(0 = 전부). 한 문제만 만들어 볼 때 1")
    a = ap.parse_args(); a.bases = a.bases.split(","); P = Pool(a.run, a)
    D = P.derived_pool()["selected"]; print("① 파생 대상", len(D), [d["eid"] for d in D], f"${P.cost:.2f}", flush=True)
    if a.D: D = D[:a.D]; print("② 이후로 넘기는 파생 대상", [d["eid"] for d in D], flush=True)
    if a.upto < 2: return
    C = P.unknowns(D); print("② 미지 대상", len(C), f"${P.cost:.2f}", flush=True)
    if a.upto < 3: return
    HP = P.hidden_pool(C); print("③ 숨은 조건", {k: len(v["top"]) for k, v in HP.items()}, f"${P.cost:.2f}", flush=True)
    if a.upto < 4: return
    PRS = P.pairs(C, HP); print("④ 쌍", PRS["picked"], flush=True)
    if a.upto < 5: return
    seeds = P.assemble(PRS); print("⑤ 시드", seeds, f"${P.cost:.2f}", flush=True)
    P.put("meta.json", {"args": vars(a), "cost_this_run": P.cost})


if __name__ == "__main__":
    main()
