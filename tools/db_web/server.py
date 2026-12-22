"""기출 DB 뷰어: 과목별 SQLite DB(스키마 추출·논리 요약·쌍 판정 결과)를 표로 보고, 거르고, 정렬하고, SQL로 묻는다.

    python3 tools/db_web/server.py [--port 8766]
    → 브라우저에서 http://127.0.0.1:8766

DB는 읽기 전용으로 연다(mode=ro). 이 화면에서 DB가 바뀌는 일은 없다.
"""
import sys, json, csv, io, time, pathlib, argparse, sqlite3, re
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs, quote

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from subjects import SUBJECTS

HERE = pathlib.Path(__file__).parent
DBS = {code: s["dir"] / s["db"] for code, s in SUBJECTS.items()}

# 다른 표를 가리키는 열: (표, 열) → (대상 표, 대상 열). 셀을 누르면 대상 행으로 간다.
LINKS = {
    ("items", "problem_id"): ("problems", "id"),
    ("similarity", "x"): ("items", "key"), ("similarity", "y"): ("items", "key"),
    ("similarity", "x_problem"): ("problems", "id"), ("similarity", "y_problem"): ("problems", "id"),
    ("branches", "problem_id"): ("problems", "id"),
    ("branch_leaves", "branch_key"): ("branches", "key"), ("branch_leaves", "problem_id"): ("problems", "id"),
    ("exclusions", "problem_id"): ("problems", "id"), ("exclusions", "leaf_key"): ("branch_leaves", "key"),
    ("item_links", "problem_id"): ("problems", "id"), ("item_links", "src"): ("items", "key"), ("item_links", "dst"): ("items", "key"),
    ("problem_edges", "a"): ("problems", "id"), ("problem_edges", "b"): ("problems", "id"),
}
# 표마다 행을 대표하는 열(상세 보기·링크 대상)
PK = {"problems": "id", "items": "key", "similarity": "pair_id", "branches": "key", "branch_leaves": "key"}

OPS = {"contains": "LIKE", "not_contains": "NOT LIKE", "eq": "=", "ne": "!=", "gt": ">", "lt": "<", "gte": ">=", "lte": "<=",
       "empty": None, "notempty": None}


def conn(db):
    if db not in DBS: raise ValueError("알 수 없는 DB: " + db)
    c = sqlite3.connect(f"file:{DBS[db]}?mode=ro", uri=True, check_same_thread=False)
    c.row_factory = sqlite3.Row
    return c


def schema(c):
    out = []
    for r in c.execute("SELECT name, type FROM sqlite_master WHERE type IN ('table','view') AND name NOT LIKE 'sqlite_%' ORDER BY type, name"):
        cols = [{"name": x["name"], "type": x["type"]} for x in c.execute(f'PRAGMA table_info("{r["name"]}")')]
        n = c.execute(f'SELECT COUNT(*) FROM "{r["name"]}"').fetchone()[0]
        out.append({"name": r["name"], "type": r["type"], "count": n, "cols": cols, "pk": PK.get(r["name"])})
    return out


def where(c, table, q, filters):
    cols = [x["name"] for x in c.execute(f'PRAGMA table_info("{table}")')]
    w, args = [], []
    if q:
        w.append("(" + " OR ".join(f'CAST("{k}" AS TEXT) LIKE ?' for k in cols) + ")"); args += [f"%{q}%"] * len(cols)
    for f in filters or []:
        k, op, v = f.get("col"), f.get("op"), f.get("val", "")
        if k not in cols or op not in OPS: continue
        if op == "empty": w.append(f'("{k}" IS NULL OR CAST("{k}" AS TEXT) IN (\'\', \'[]\', \'{{}}\'))'); continue
        if op == "notempty": w.append(f'("{k}" IS NOT NULL AND CAST("{k}" AS TEXT) NOT IN (\'\', \'[]\', \'{{}}\'))'); continue
        if op in ("contains", "not_contains"): w.append(f'CAST("{k}" AS TEXT) {OPS[op]} ?'); args.append(f"%{v}%"); continue
        try: v = float(v) if op in ("gt", "lt", "gte", "lte") else v
        except ValueError: pass
        w.append(f'"{k}" {OPS[op]} ?'); args.append(v)
    return cols, (" WHERE " + " AND ".join(w) if w else ""), args


def rows(p, limit_cap=1000):
    c = conn(p["db"]); t = p["table"]
    if t not in {x["name"] for x in c.execute("SELECT name FROM sqlite_master WHERE type IN ('table','view')")}: raise ValueError("알 수 없는 표: " + t)
    cols, w, args = where(c, t, p.get("q", ""), json.loads(p.get("f") or "[]"))
    order = ""
    if p.get("sort") in cols: order = f' ORDER BY "{p["sort"]}" {"DESC" if p.get("dir") == "desc" else "ASC"}'
    total = c.execute(f'SELECT COUNT(*) FROM "{t}"{w}', args).fetchone()[0]
    lim = min(int(p.get("limit") or 100), limit_cap) if limit_cap else -1
    off = int(p.get("offset") or 0)
    cur = c.execute(f'SELECT * FROM "{t}"{w}{order} LIMIT ? OFFSET ?', args + [lim, off])
    return {"cols": cols, "rows": [list(r) for r in cur], "total": total}


def run_sql(db, sql, limit=5000):
    c = conn(db); t0 = time.time()
    cur = c.execute(sql)
    cols = [d[0] for d in cur.description] if cur.description else []
    data = cur.fetchmany(limit + 1) if cols else []
    return {"cols": cols, "rows": [list(r) for r in data[:limit]], "truncated": len(data) > limit,
            "total": min(len(data), limit), "ms": round((time.time() - t0) * 1000)}


def related(db, table, val):
    """이 행을 가리키는 다른 표의 행 수."""
    c = conn(db); out = []
    for (t, k), (tt, tk) in LINKS.items():
        if tt == table:
            n = c.execute(f'SELECT COUNT(*) FROM "{t}" WHERE "{k}" = ?', (val,)).fetchone()[0]
            if n: out.append({"table": t, "col": k, "count": n})
    return out


def to_csv(cols, data):
    b = io.StringIO(); w = csv.writer(b); w.writerow(cols); w.writerows(data)
    return ("﻿" + b.getvalue()).encode("utf-8")  # 엑셀이 한글을 바로 읽도록 BOM


class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass

    def send(self, code, body, ctype="application/json; charset=utf-8", extra=None):
        if not isinstance(body, bytes): body = json.dumps(body, ensure_ascii=False, default=str).encode()
        self.send_response(code); self.send_header("Content-Type", ctype); self.send_header("Content-Length", str(len(body)))
        for k, v in (extra or {}).items(): self.send_header(k, v)
        self.end_headers(); self.wfile.write(body)

    def do_GET(self):
        u = urlparse(self.path); p = {k: v[0] for k, v in parse_qs(u.query).items()}
        try:
            if u.path in ("/", "/index.html"):
                return self.send(200, (HERE / "index.html").read_bytes(), "text/html; charset=utf-8")
            if u.path == "/api/meta":
                return self.send(200, {"dbs": [{"code": k, "name": SUBJECTS[k]["name"], "path": str(v.relative_to(ROOT)),
                                                "tables": schema(conn(k)) if v.exists() else [], "exists": v.exists()} for k, v in DBS.items()],
                                       "links": [{"table": t, "col": k, "to": tt, "to_col": tk} for (t, k), (tt, tk) in LINKS.items()]})
            if u.path == "/api/rows": return self.send(200, rows(p))
            if u.path == "/api/related": return self.send(200, related(p["db"], p["table"], p["val"]))
            if u.path == "/api/csv":
                r = run_sql(p["db"], p["sql"], 10 ** 7) if p.get("sql") else rows(p, limit_cap=None)
                name = (p.get("table") or "query") + ".csv"
                return self.send(200, to_csv(r["cols"], r["rows"]), "text/csv; charset=utf-8",
                                 {"Content-Disposition": f"attachment; filename*=UTF-8''{quote(p['db'] + '_' + name)}"})
            self.send(404, {"error": "not found"})
        except Exception as e:
            self.send(400, {"error": f"{type(e).__name__}: {e}"})

    def do_POST(self):
        u = urlparse(self.path)
        try:
            body = json.loads(self.rfile.read(int(self.headers.get("Content-Length") or 0)) or b"{}")
            if u.path == "/api/sql": return self.send(200, run_sql(body["db"], body["sql"], int(body.get("limit") or 5000)))
            self.send(404, {"error": "not found"})
        except Exception as e:
            self.send(400, {"error": f"{type(e).__name__}: {e}"})


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--port", type=int, default=8766); a = ap.parse_args()
    print(f"기출 DB 뷰어: http://127.0.0.1:{a.port}", flush=True)
    ThreadingHTTPServer(("127.0.0.1", a.port), H).serve_forever()
