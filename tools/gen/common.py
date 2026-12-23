"""생성 실험 공통: LLM 호출(claude CLI), JSON 추출, DB 레퍼런스 팩."""
import json, os, sqlite3, subprocess, pathlib, re, time, os

ROOT = pathlib.Path(__file__).resolve().parents[2]
import sys as _sys; _sys.path.insert(0, str(ROOT / "tools"))
import subjects as SUBJ  # 환경변수 SUBJECT로 과목 선택
SD, DB = SUBJ.SD, SUBJ.DB
OUT = ROOT / "data/processed/killer/gen_exp"; OUT.mkdir(exist_ok=True)
MODEL = os.environ.get("CLAUDE_MODEL", "claude-opus-5-5")  # 별칭 opus는 업데이트로 바뀌므로 고정한다

import prompts as _PR  # 정의 블록 원본: prompts/common/ (실험 1~3 스크립트가 이 상수를 쓴다)
NOVELTY = _PR.render("common/novelty")
DERIVED_DEF = _PR.render("common/derived_def")


# 백엔드 선택: 환경변수 LLM. 없으면 claude CLI(opus).
#   LLM=deploy:deepseek-ai/deepseek-v4.1-flash-1214   → Deploy(deploy.com) OpenAI 호환 API
# Deploy 키: 환경변수 DEPLOY_API_KEY 또는 ~/.config/celetial/deploy_api_key (저장소 밖)
LLM = os.environ.get("LLM", "")
DEPLOY_URL = "https://api-cdn.deploy.com/api/v1/chat/completions"
DEPLOY_PRICE = {"deepseek-ai/deepseek-v4.1-flash-1214": (0.10, 0.35, 0.003),  # $/M 입력, 출력, 캐시 읽기 (2026-12-22 가격표)
                "deepseek-ai/deepseek-v4.1-flash-1017": (0.10, 0.35, 0.003)}


def _deploy_key():
    k = os.environ.get("DEPLOY_API_KEY")
    if k: return k.strip()
    return (pathlib.Path.home() / ".config/celetial/deploy_api_key").read_text().strip()


def _deploy(prompt, model):
    """한 번 호출 → (본문 텍스트, 비용 $, usage). 사고 과정(reasoning_content)은 본문에 넣지 않는다."""
    import urllib.request
    body = json.dumps({"model": model, "messages": [{"role": "user", "content": prompt}],
                       "reasoning_effort": os.environ.get("REASONING", "high")}).encode()
    req = urllib.request.Request(DEPLOY_URL, body, {"Authorization": "Bearer " + _deploy_key(), "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=2400) as r: res = json.loads(r.read())
    u = res.get("usage", {}); pi, po, pc = DEPLOY_PRICE.get(model, (0, 0, 0))
    cached = (u.get("prompt_tokens_details") or {}).get("cached_tokens", 0) or 0
    cost = ((u.get("prompt_tokens", 0) - cached) * pi + cached * pc + u.get("completion_tokens", 0) * po) / 1e6
    return res["choices"][0]["message"].get("content") or "", cost, u


def llm(prompt, retries=4):
    last = ""
    for _ in range(retries + 1):
        try:
            if LLM.startswith("deploy:"):
                txt, cost, _u = _deploy(prompt, LLM.split(":", 1)[1])
                obj = extract_json(txt)
                if obj is not None: return obj, cost, txt
                last = txt
            else:
                r = subprocess.run(["claude", "-p", "--model", MODEL, "--output-format", "json", "--tools", ""],
                                   input=prompt, capture_output=True, text=True, cwd="/private/tmp", timeout=2400)
                try:
                    res = json.loads(r.stdout)
                    txt = res.get("result", "")
                    obj = extract_json(txt)
                    if obj is not None:
                        return obj, res.get("total_cost_usd", 0.0), txt
                    last = txt
                except Exception as e:
                    last = f"{e} {r.stdout[:300]} {r.stderr[:300]}"
        except Exception as e:
            last = f"{type(e).__name__}: {e}"
        time.sleep(5 * 3 ** _)  # 5, 15, 45, 135초: CLI 시작 지연·일시 오류에 대비
    raise RuntimeError("LLM JSON 실패: " + last[:500])


def extract_json(txt):
    m = re.findall(r"```(?:json)?\s*(.*?)```", txt, re.S)
    for c in (m[::-1] if m else []) + [txt]:
        c = c.strip()
        for i, ch in enumerate(c):
            if ch in "{[":
                try:
                    obj, _ = json.JSONDecoder().raw_decode(c[i:])
                    return obj
                except Exception:
                    continue
    return None


def con():
    c = sqlite3.connect(DB); c.row_factory = sqlite3.Row; return c


def compact_schema(raw):
    r = json.loads(raw) if isinstance(raw, str) else raw
    keep = ["unknowns", "givens", "derived", "hidden_conditions", "direct_conditions", "branches", "exclusions",
            "남은갈래", "이산끝", "연속끝", "출력", "출력내용", "유형"]
    return json.dumps({k: r.get(k) for k in keep}, ensure_ascii=False)


def base_pack(base):
    c = con()
    p = c.execute("SELECT * FROM problems WHERE id=?", (base,)).fetchone()
    dkeys = [r["key"] for r in c.execute("SELECT key FROM items WHERE problem_id=? AND kind='파생 대상'", (base,))]
    hkeys = [r["key"] for r in c.execute("SELECT key FROM items WHERE problem_id=? AND kind='숨은 조건'", (base,))]
    sim = lambda keys, kind: [dict(r) for r in c.execute(
        f"SELECT * FROM similarity WHERE 유사=1 AND kind=? AND (x IN ({','.join('?'*len(keys))}) OR y IN ({','.join('?'*len(keys))}))",
        (kind, *keys, *keys))] if keys else []
    sd, sh = sim(dkeys, "파생 대상"), sim(hkeys, "숨은 조건")
    linked_d = sorted({k for s in sd for k in (s["x"], s["y"])} - set(dkeys))
    linked_problems = sorted({s["x_problem"] for s in sd + sh} | {s["y_problem"] for s in sd + sh} - {base})
    item = lambda k: dict(c.execute("SELECT key,problem_id,원문,해석된꼴,사슬,라벨,요약,성질 FROM items WHERE key=?", (k,)).fetchone())
    banned_h = [dict(r) for r in c.execute(
        f"SELECT key,problem_id,원문,해석된꼴,라벨 FROM items WHERE kind='숨은 조건' AND (조건번호 IS NULL OR 조건번호 NOT IN ('ㄱ','ㄴ','ㄷ')) AND problem_id IN ({','.join('?'*(len(linked_problems)+1))})",
        (base, *linked_problems))]
    return {"base": base, "problem": p["problem"], "schema": compact_schema(p["raw_json"]),
            "base_derived": [item(k) for k in dkeys], "base_hidden": [item(k) for k in hkeys],
            "linked_derived": [item(k) for k in linked_d], "linked_problems": linked_problems, "banned_hidden": banned_h}


def all_items(kind):
    c = con()
    extra = " AND (조건번호 IS NULL OR 조건번호 NOT IN ('ㄱ','ㄴ','ㄷ'))" if kind == "숨은 조건" else ""
    return [dict(r) for r in c.execute(f"SELECT key,원문,해석된꼴,라벨 FROM items WHERE kind=?{extra} ORDER BY key", (kind,))]


def fmt_items(rows, fields=("원문", "해석된꼴")):
    return "\n".join(f"- [{r['key']}] " + " || ".join(f"{f}: {(r.get(f) or '').strip()}" for f in fields) for r in rows)


def save(name, obj):
    (OUT / name).write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf-8")


def load(name):
    p = OUT / name
    return json.loads(p.read_text()) if p.exists() else None
