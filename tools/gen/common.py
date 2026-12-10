"""생성 실험 공통: LLM 호출(claude CLI), JSON 추출, DB 레퍼런스 팩."""
import json, sqlite3, subprocess, pathlib, re, time

ROOT = pathlib.Path(__file__).resolve().parents[2]
SD = ROOT / "data/processed/killer/schema_v03"
DB = SD / "calc1_killer.sqlite"
OUT = ROOT / "data/processed/killer/gen_exp"; OUT.mkdir(exist_ok=True)
MODEL = "opus"

NOVELTY = """### 참신함(낯섦)의 정의
참신함은 **다르기만 한 것이 아니라 낯설어야 한다.**
- 기출을 모두 풀어 본 학생이 처음 보고 "이런 건 처음 본다"고 느껴야 한다.
- 그러면서도 수능 미적분I의 언어와 도구로 자연스럽게 해석할 수 있어야 한다.

다음은 낯섦이 아니다.
- 기출 장치에서 숫자, 차수, 구간, 문자만 바꾼 것
- 기출 장치 두 개를 그대로 이어 붙인 것
- 미적분I 범위 밖의 개념을 끌어온 것: 지수·로그·삼각함수, 수열, 미적분II 내용 등
- 이유 없이 복잡하게만 만든 것

낯섦 척도 (1~5)
1. 기출 패턴 그대로다. 표현만 바뀌었다.
2. 익숙한 장치의 변형이다. 숫자, 구간, 차수 수준.
3. 익숙한 장치들의 새로운 조합이다.
4. 처음 보는 장치나 관점이다. 다만 기출의 사고를 연장하면 닿는다.
5. 처음 보는 장치나 관점이고, 해석하는 순간이 하나의 발견처럼 느껴진다.

### 미적분I 범위
- 다항함수 중심의 함수의 극한과 연속, 미분, 적분
- 절댓값, 구간별 정의, 극한 기호, 정적분으로 정의한 함수, 개수 함수 등은 사용 가능하다."""

DERIVED_DEF = """### 파생 대상과 논리 유사의 정의
- **파생 대상**은 미지의 대상(주로 함수 f)을 특정 방식으로 비춰 보여 주는 장치(렌즈)다.
  - 해석하면 어떤 작업 대상으로 환원된다.
  - f의 어떤 성질(노출 성질)을 드러낸다. 예: 근의 위치, 근의 중복도, 근 간격, 부호 변화점, 극값의 위치와 높이, 접합점의 값과 미분계수, 교차점
- 두 파생 대상이 **논리적으로 유사**하다는 것은 같은 렌즈이고 같은 노출 성질을 드러낸다는 뜻이다.
- **사슬**: 원문에서 해석된 꼴까지 수학적 어휘가 바뀌는 번역 단계의 나열이다. 화살표 수 = 단계 수."""


def llm(prompt, retries=2):
    last = ""
    for _ in range(retries + 1):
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
        time.sleep(2)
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
