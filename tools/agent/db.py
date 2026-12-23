"""기출 DB 조회 (읽기 전용). 에이전트 작업 폴더에서 python3 db.py ... 로 쓴다.

  python3 db.py search <낱말> [--kind 파생|숨은] [--n 20]   원문·해석된꼴·라벨·요약에서 찾기
  python3 db.py item <key>                                  항목 하나 (원문, 해석된꼴, 사슬, 라벨, 요약, 성질)
  python3 db.py problem <문항 id>                            문항 전문과 그 문항의 항목들
  python3 db.py similar <key>                               논리가 같다고 판정된 다른 기출 항목
  python3 db.py labels [--kind 파생|숨은]                    라벨 목록과 개수
  python3 db.py sql "SELECT ..."                            직접 질의 (읽기 전용)
베이스 문항은 겉보기를 베끼지 않도록 원문을 보여 주지 않는다(라벨·요약·성질만).
"""
import json, sqlite3, sys, os, argparse
WS = os.path.dirname(os.path.abspath(__file__))
CFG = json.load(open(os.path.join(WS, "config.json")))
c = sqlite3.connect(f"file:{CFG['db']}?mode=ro", uri=True); c.row_factory = sqlite3.Row
BASE = CFG["base"]
KIND = {"파생": "파생 대상", "숨은": "숨은 조건", None: None}


def show(r, full=True):
    d = dict(r)
    if d.get("problem_id") == BASE:  # 베이스는 논리만
        d = {k: d.get(k) for k in ("key", "problem_id", "kind", "라벨", "요약", "성질")}; d["주의"] = "베이스 문항: 원문은 보여 주지 않는다"
    elif not full:
        d = {k: d.get(k) for k in ("key", "kind", "원문", "해석된꼴", "라벨")}
    return d


ap = argparse.ArgumentParser(); ap.add_argument("cmd"); ap.add_argument("arg", nargs="?"); ap.add_argument("--kind"); ap.add_argument("--n", type=int, default=20)
a = ap.parse_args(); out = None
if a.cmd == "search":
    q = f"%{a.arg}%"; k = KIND[a.kind]
    rows = c.execute("SELECT * FROM items WHERE (원문 LIKE ? OR 해석된꼴 LIKE ? OR 라벨 LIKE ? OR 요약 LIKE ?)" + (" AND kind=?" if k else "") + " LIMIT ?",
                     (q, q, q, q, *([k] if k else []), a.n)).fetchall()
    out = [show(r, False) for r in rows]
elif a.cmd == "item":
    r = c.execute("SELECT * FROM items WHERE key=?", (a.arg,)).fetchone(); out = show(r) if r else "없음"
elif a.cmd == "problem":
    if a.arg == BASE: out = {"주의": "베이스 문항 원문은 보여 주지 않는다", "items": [show(r) for r in c.execute("SELECT * FROM items WHERE problem_id=?", (a.arg,))]}
    else:
        p = c.execute("SELECT id, answer, problem FROM problems WHERE id=?", (a.arg,)).fetchone()
        out = {"problem": dict(p) if p else "없음", "items": [show(r, False) for r in c.execute("SELECT * FROM items WHERE problem_id=?", (a.arg,))]}
elif a.cmd == "similar":
    out = [dict(r) for r in c.execute("SELECT x, y, 공유_논리, 차이 FROM similarity WHERE 유사=1 AND (x=? OR y=?)", (a.arg, a.arg))]
elif a.cmd == "labels":
    k = KIND[a.kind]
    out = [dict(r) for r in c.execute("SELECT kind, 라벨, COUNT(*) n FROM items" + (" WHERE kind=?" if k else "") + " GROUP BY kind, 라벨 ORDER BY n DESC", ([k] if k else []))]
elif a.cmd == "sql":
    if BASE in a.arg: out = "베이스 문항은 sql로 조회하지 않는다. item/problem을 쓴다."
    else: out = [dict(r) for r in c.execute(a.arg)]
else:
    print(__doc__); sys.exit(1)
print(json.dumps(out, ensure_ascii=False, indent=1))
