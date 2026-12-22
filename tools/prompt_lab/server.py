"""프롬프트 실험실: prompts/*.md 를 읽고 고치고, 실제 입력 데이터로 claude CLI를 불러 본다.

    python3 tools/prompt_lab/server.py [--port 8765]
    → 브라우저에서 http://127.0.0.1:8765

샘플(입력 데이터)은 먼저 만들어 둔다: SUBJECT=calc2 python3 tools/prompt_lab/samples.py
실행 기록: data/processed/killer/prompt_lab/runs/<프롬프트>/<시각>.json
저장 버튼은 prompts/ 의 파일을 바로 고친다 → 파이프라인의 다음 실행에 그대로 반영된다.
"""
import sys, json, time, pathlib, argparse, subprocess, threading, datetime, re
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools")); sys.path.insert(0, str(ROOT / "tools/gen"))
import prompts as PR
from common import extract_json

HERE = pathlib.Path(__file__).parent
LAB = ROOT / "data/processed/killer/prompt_lab"
SAMPLES, RUNS = LAB / "samples", LAB / "runs"
MODELS = ["opus", "sonnet", "haiku"]

# 프롬프트를 쓰는 모든 단계 (순서 = 파이프라인 순서). 나머지 파일은 '블록'(다른 프롬프트에 포함되는 조각)이다.
STEPS = [
    ("과목 준비 (DB)", "db/extract", "스키마 추출", "문항 1개 → 스키마 JSON", "tools/schema/extract.py"),
    ("과목 준비 (DB)", "db/summarize", "논리 요약", "항목 30개씩 → 라벨·성질·요약 (검색 키)", "tools/similarity/hybrid.py summarize"),
    ("과목 준비 (DB)", "db/retrieve", "후보 검색", "질의 26개씩, 요약 목록에서 최대 k개 후보", "tools/similarity/hybrid.py retrieve"),
    ("과목 준비 (DB)", "db/judge", "쌍 판정", "후보 쌍 48개씩 → 유사 여부 (본체를 보고)", "tools/similarity/run_judge.py · hybrid.py judge"),
    ("① 파생 대상", "draft/1_ideas", "아이디어 발산", "아이디어 n개", "tools/gen/pool.py derived_base"),
    ("① 파생 대상", "draft/1_select", "선택", "아이디어 중 k개", "tools/gen/pool.py derived_base"),
    ("① 파생 대상", "draft/1_elab", "상세화", "선택한 아이디어 → 스키마 인스턴스", "tools/gen/pool.py derived_base"),
    ("① 파생 대상", "draft/1_critic", "비평", "라운드마다 후보 비평", "tools/gen/pool.py derived_base"),
    ("① 파생 대상", "draft/1_revise", "수정", "비평 반영 → 다음 라운드 후보 k개", "tools/gen/pool.py derived_base"),
    ("② 미지 대상", "draft/2_unknown", "미지 대상 정하기", "파생 대상마다 미지 대상", "tools/gen/pool.py unknowns"),
    ("③ 숨은 조건", "draft/3_gen", "생성", "숨은 조건 후보 k개", "tools/gen/pool.py hidden_one"),
    ("③ 숨은 조건", "draft/3_critic", "비평", "라운드마다 후보 비평", "tools/gen/pool.py hidden_one"),
    ("③ 숨은 조건", "draft/3_revise", "수정", "비평 반영 → 다음 라운드 후보 k개", "tools/gen/pool.py hidden_one"),
    ("③ 숨은 조건", "draft/3_eval", "평가", "최종 후보 채점 → 상위 N개", "tools/gen/pool.py hidden_pool"),
    ("⑤ 조립", "draft/5_assemble", "조립", "쌍 → 완성된 문항 드래프트(시드)", "tools/gen/pool.py assemble"),
    ("닫힌 최적화", "opt/judge", "그룹 판정", "G1~G4 체크리스트 판정 (group 변수로 그룹 선택)", "tools/opt/loop.py judge"),
    ("닫힌 최적화", "opt/fix", "그룹 수정", "걸린 항목만 수정 범위 안에서 고침", "tools/opt/loop.py step"),
]
STEP_NAMES = {s[1] for s in STEPS}


def all_files():
    names = sorted({str(p.relative_to(PR.DIR))[: -len(".ko.md")] for p in PR.DIR.rglob("*.ko.md")})
    return [n for n in names if n not in STEP_NAMES]


def samples(name):
    f = SAMPLES / (name.replace("/", "__") + ".json")
    return json.loads(f.read_text()) if f.exists() else []


_cache = {}
def sample(name, sid):
    key = (name, sid)
    if key not in _cache:
        for s in samples(name): _cache[(name, s["id"])] = s
    return _cache.get(key)


def run_claude(prompt, model):
    t0 = time.time()
    r = subprocess.run(["claude", "-p", "--model", model, "--output-format", "json", "--tools", ""],
                       input=prompt, capture_output=True, text=True, cwd="/private/tmp", timeout=2400)
    secs = time.time() - t0
    try:
        res = json.loads(r.stdout)
    except Exception:
        return {"error": (r.stdout[-2000:] + "\n" + r.stderr[-2000:]).strip() or "claude CLI 출력 없음", "secs": secs}
    txt = res.get("result", "")
    obj = extract_json(txt)
    if obj is None:  # JSONL 형식(요약·검색·쌍 판정)
        rows = []
        for line in txt.splitlines():
            line = line.strip().strip("`")
            if line.startswith("{"):
                try: rows.append(json.loads(line))
                except Exception: pass
        obj = rows or None
    return {"text": txt, "json": obj, "cost": res.get("total_cost_usd", 0.0), "secs": secs, "is_error": res.get("is_error", False)}


class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass

    def send(self, obj, code=200, ctype="application/json; charset=utf-8"):
        b = obj if isinstance(obj, bytes) else json.dumps(obj, ensure_ascii=False).encode()
        self.send_response(code); self.send_header("Content-Type", ctype); self.send_header("Content-Length", str(len(b)))
        self.send_header("Cache-Control", "no-store"); self.end_headers(); self.wfile.write(b)

    def body(self):
        n = int(self.headers.get("Content-Length", 0)); return json.loads(self.rfile.read(n) or b"{}")

    def do_GET(self):
        u = urlparse(self.path); q = {k: v[0] for k, v in parse_qs(u.query).items()}
        try:
            if u.path in ("/", "/index.html"):
                return self.send((HERE / "index.html").read_bytes(), ctype="text/html; charset=utf-8")
            if u.path == "/api/catalog":
                return self.send({"steps": [dict(stage=a, name=b, title=c, desc=d, code=e, n_samples=len(samples(b))) for a, b, c, d, e in STEPS],
                                  "blocks": all_files(), "models": MODELS, "langs": list(PR.LANGS)})
            if u.path == "/api/file":
                n = q["name"]; out = {}
                for lang in PR.LANGS:
                    p = PR.path(n, lang)
                    out[lang] = p.read_text(encoding="utf-8") if p.exists() else None
                out["includes"] = PR.includes(n, "ko")
                out["used_by"] = [s for s in [x[1] for x in STEPS] + all_files() if s != n and n in PR.includes(s, "ko")]
                return self.send(out)
            if u.path == "/api/samples":
                return self.send([{k: s[k] for k in ("id", "label", "subject", "source")} for s in samples(q["name"])])
            if u.path == "/api/sample":
                return self.send(sample(q["name"], q["id"]) or {})
            if u.path == "/api/runs":
                d = RUNS / q["name"].replace("/", "__")
                out = []
                for f in sorted(d.glob("*.json"), reverse=True) if d.exists() else []:
                    r = json.loads(f.read_text())
                    out.append({k: r.get(k) for k in ("id", "at", "lang", "model", "sample", "cost", "secs", "error", "note")})
                return self.send(out)
            if u.path == "/api/run":
                return self.send(json.loads((RUNS / q["name"].replace("/", "__") / f"{q['id']}.json").read_text()))
            return self.send({"error": "없는 경로"}, 404)
        except Exception as e:
            return self.send({"error": f"{type(e).__name__}: {e}"}, 500)

    def do_POST(self):
        u = urlparse(self.path)
        try:
            b = self.body()
            if u.path == "/api/file":   # 저장
                p = PR.path(b["name"], b["lang"]); p.parent.mkdir(parents=True, exist_ok=True)
                t = b["text"]; p.write_text(t if t.endswith("\n") else t + "\n", encoding="utf-8")
                return self.send({"ok": True, "saved": str(p.relative_to(ROOT))})
            if u.path in ("/api/render", "/api/exec"):
                n, lang, over = b["name"], b["lang"], b.get("over") or {}
                s = sample(n, b["sample"]) if b.get("sample") else None
                vals = dict(s["vars"]) if s else {}
                vals.update(b.get("vars_over") or {})
                subj = s["subject"] if s else None
                ctx = {**PR.subject_vars(subj), **vals}
                fields = list(dict.fromkeys(PR.VAR.findall(PR.expand(n, lang, ctx, over))))
                missing = [f for f in fields if f not in ctx]
                if missing:
                    return self.send({"error": f"입력 데이터에 없는 변수: {', '.join(missing)}", "fields": fields, "missing": missing}, 400)
                prompt = PR.render(n, lang, over, _subject=subj, **vals)
                if u.path == "/api/render":
                    return self.send({"prompt": prompt, "chars": len(prompt), "fields": fields, "subject_vars": PR.subject_vars(subj)})
                model = b.get("model") if b.get("model") in MODELS else "opus"
                res = run_claude(prompt, model)
                now = datetime.datetime.now(); rid = now.strftime("%Y%m%d-%H%M%S-") + lang
                rec = {"id": rid, "at": now.isoformat(timespec="seconds"), "name": n, "lang": lang, "model": model, "sample": b.get("sample"),
                       "templates": {k: PR.raw(k, lang, over) for k in [n] + PR.includes(n, lang, ctx, over)},
                       "edited": sorted(over), "prompt": prompt, **res}
                d = RUNS / n.replace("/", "__"); d.mkdir(parents=True, exist_ok=True)
                (d / f"{rid}.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1))
                return self.send(rec)
            return self.send({"error": "없는 경로"}, 404)
        except Exception as e:
            return self.send({"error": f"{type(e).__name__}: {e}"}, 500)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--port", type=int, default=8765); ap.add_argument("--host", default="127.0.0.1")
    a = ap.parse_args()
    print(f"프롬프트 실험실: http://{a.host}:{a.port}", flush=True)
    ThreadingHTTPServer((a.host, a.port), H).serve_forever()
