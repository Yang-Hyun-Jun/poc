"""킬러 문항 관계형 DB(SQLite) 구축. 과목은 환경변수 SUBJECT(기본 calc1, tools/subjects.py).

입력
- <스키마폴더>/input_*.jsonl, all.jsonl          : 문항 메타와 스키마 추출 결과
- <스키마폴더>/similarity/hybrid/summaries.jsonl : 항목별 논리 요약
- <스키마폴더>/similarity/hybrid/judgments.jsonl : 후보 쌍 논리 유사도 판정 (v1.1)

출력: <스키마폴더>/<과목>_killer.sqlite

테이블
- problems           문항 1행. 메타 + 유형/끝 상태/출력 + 원본 스키마 JSON(raw_json)
- items              스키마 항목 1행. kind ∈ {미지 대상, 주어진 재료, 파생 대상, 숨은 조건, 직접 조건}
- item_links         같은 문항 안의 항목 관계 (숨은/직접 조건 → 대상, 파생 대상 → 재료)
- branches, branch_leaves, exclusions   분기·갈래·배제
- similarity         다른 문항 항목 사이의 논리 유사도 판정 (파생↔파생, 숨은↔숨은). 판정되지 않은 쌍은 후보에서 빠진 쌍
- problem_edges(view) 문항 쌍 단위로 집계한 유사 연결

사용: [SUBJECT=calc2] python3 tools/db/build_db.py
"""
import json, sqlite3, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
import sys; sys.path.insert(0, str(ROOT / "tools")); import subjects as SUBJ
SD, SIM, DB = SUBJ.SD, SUBJ.SIM, SUBJ.DB

DDL = """
CREATE TABLE problems(
  id TEXT PRIMARY KEY, year INT, exam TEXT, subject TEXT, number INT, score INT, answer TEXT,
  problem TEXT, choices TEXT, figure_description TEXT, img TEXT,
  유형 TEXT, 총번역수 INT, 이산끝 TEXT, 연속끝 TEXT, 출력 TEXT, 출력내용 TEXT, 비고 TEXT, raw_json TEXT);
CREATE TABLE items(
  key TEXT PRIMARY KEY, problem_id TEXT REFERENCES problems(id), kind TEXT, local_id TEXT,
  원문 TEXT, 해석된꼴 TEXT, 사슬 TEXT, 사슬단계 INT, 조건번호 TEXT, 겨냥 TEXT, extra TEXT,
  라벨 TEXT, 성질 TEXT, 요약 TEXT);
CREATE TABLE item_links(problem_id TEXT, src TEXT REFERENCES items(key), dst TEXT REFERENCES items(key), rel TEXT);
CREATE TABLE branches(key TEXT PRIMARY KEY, problem_id TEXT, local_id TEXT, 상위갈래 TEXT, 여는계기 TEXT, 여는근거 TEXT, 나누는기준 TEXT, 출처 TEXT);
CREATE TABLE branch_leaves(key TEXT PRIMARY KEY, branch_key TEXT REFERENCES branches(key), problem_id TEXT, local_id TEXT, 내용 TEXT, 남음 INT);
CREATE TABLE exclusions(problem_id TEXT, leaf_key TEXT REFERENCES branch_leaves(key), 사용조건 TEXT, 근거 TEXT, 배제논리 TEXT);
CREATE TABLE similarity(
  pair_id TEXT PRIMARY KEY, kind TEXT, x TEXT REFERENCES items(key), y TEXT REFERENCES items(key),
  x_problem TEXT, y_problem TEXT, 유사 INT, 확신 TEXT, 교차적합 TEXT, 공유_논리 TEXT, 차이 TEXT, 근거 TEXT,
  x_논리 TEXT, y_논리 TEXT, 비고 TEXT, judge TEXT);
CREATE INDEX ix_items_p ON items(problem_id);
CREATE INDEX ix_sim_x ON similarity(x); CREATE INDEX ix_sim_y ON similarity(y);
CREATE VIEW problem_edges AS
  SELECT kind, MIN(x_problem,y_problem) AS a, MAX(x_problem,y_problem) AS b,
         COUNT(*) AS n_similar,
         SUM(확신='높음') AS n_high,
         SUM(교차적합='양방향') AS n_cross
  FROM similarity WHERE 유사=1 GROUP BY kind, a, b;
"""

KIND = [("unknowns", "미지 대상", "U"), ("givens", "주어진 재료", "M"), ("derived", "파생 대상", "D"),
        ("hidden_conditions", "숨은 조건", "H"), ("direct_conditions", "직접 조건", "C")]
J = lambda v: json.dumps(v, ensure_ascii=False) if v is not None else None


def judge_orientation():
    """hybrid.judge 가 build_prompt 에서 쓴 난수 순서를 재현해, 각 쌍이 X/Y 뒤바뀐 채 제시됐는지 계산."""
    import random
    cand = [json.loads(l) for l in open(SIM / "hybrid/candidates.jsonl")]
    out = {}
    for b in range(0, len(cand), 48):
        ps = cand[b:b + 48]
        for kind in {p["종류"] for p in ps}:
            sub = [p for p in ps if p["종류"] == kind]
            rnd = random.Random(b)
            keys = sorted({k for p in sub for k in (p["X"], p["Y"])}); rnd.shuffle(keys)
            for p in rnd.sample(sub, len(sub)):
                out[p["pair_id"]] = not (rnd.random() < .5)
    return out


def main():
    if DB.exists(): DB.unlink()
    con = sqlite3.connect(DB); con.executescript(DDL)
    meta = {}
    for f_in in SUBJ.inputs():
        for l in open(f_in):
            p = json.loads(l); meta[p["id"]] = p
    summ = {json.loads(l)["key"]: json.loads(l) for l in open(SIM / "hybrid/summaries.jsonl")}

    for l in open(SD / "all.jsonl"):
        r = json.loads(l); p = meta[r["id"]]; pid = r["id"]
        con.execute("INSERT INTO problems VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                    (pid, p["year"], p["exam"], p["subject"], p["number"], p["score"], str(p["answer"]), p["problem"],
                     J(p.get("choices")), p.get("figure_description"), f"../problems/{pid}/original.png",
                     r["유형"], r.get("총번역수"), r.get("이산끝"), r.get("연속끝"), r.get("출력"), r.get("출력내용"), r.get("비고"),
                     J(r)))
        for field, kind, _ in KIND:
            for x in r.get(field) or []:
                key = f"{pid}/{x['id']}"
                if kind == "숨은 조건" and x.get("조건번호") in ("ㄱ", "ㄴ", "ㄷ"): pass  # 보기 조건도 항목으로는 저장
                s = summ.get(key, {})
                extra = {k: v for k, v in x.items() if k not in ("id", "원문", "해석된꼴", "사슬", "조건번호", "겨냥")}
                chain = x.get("사슬")
                con.execute("INSERT INTO items VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                            (key, pid, kind, x["id"], x.get("원문"), x.get("해석된꼴"), J(chain),
                             (len(chain) - 1) if chain else 0, x.get("조건번호"), x.get("겨냥"), J(extra),
                             s.get("라벨"), J(s.get("성질")), s.get("요약")))
                for ref in x.get("대상") or []:
                    con.execute("INSERT INTO item_links VALUES(?,?,?,?)", (pid, key, f"{pid}/{ref}", "조건→대상"))
                for ref in x.get("재료") or []:
                    con.execute("INSERT INTO item_links VALUES(?,?,?,?)", (pid, key, f"{pid}/{ref}", "파생→재료"))
        keep = set(r.get("남은갈래") or [])
        for b in r.get("branches") or []:
            bk = f"{pid}/{b['id']}"
            con.execute("INSERT INTO branches VALUES(?,?,?,?,?,?,?,?)", (bk, pid, b["id"], b.get("상위갈래"), b.get("여는계기"),
                        J(b.get("여는근거")), b.get("나누는기준"), b.get("출처")))
            for g in b.get("갈래") or []:
                con.execute("INSERT OR REPLACE INTO branch_leaves VALUES(?,?,?,?,?,?)",
                            (f"{pid}/{g['id']}", bk, pid, g["id"], g.get("내용"), int(g["id"] in keep)))
        for e in r.get("exclusions") or []:
            con.execute("INSERT INTO exclusions VALUES(?,?,?,?,?)", (pid, f"{pid}/{e.get('대상갈래')}", J(e.get("사용조건")),
                        e.get("근거"), e.get("배제논리")))

    swapped = judge_orientation()
    for l in open(SIM / "hybrid/judgments.jsonl"):
        o = json.loads(l)
        if swapped.get(o["pair_id"]):  # 판정 프롬프트에서 X/Y가 뒤바뀌어 제시된 쌍: 논리 서술을 저장 순서에 맞춘다
            o["X_논리"], o["Y_논리"] = o.get("Y_논리"), o.get("X_논리")
        con.execute("INSERT INTO similarity VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                    (o["pair_id"], o["종류"], o["X"], o["Y"], o["X"].split("/")[0], o["Y"].split("/")[0], int(bool(o["유사"])),
                     o.get("확신"), o.get("교차적합"), o.get("공유_논리"), o.get("차이"), o.get("근거"),
                     o.get("X_논리"), o.get("Y_논리"), o.get("비고"), "hybrid-v1.1"))
    con.commit()
    for t in ("problems", "items", "item_links", "branches", "branch_leaves", "exclusions", "similarity", "problem_edges"):
        print(t, con.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0])
    con.close(); print("wrote", DB)


if __name__ == "__main__":
    main()
