"""2단계: 체크리스트 v0을 킬러 기출 343문항 전부에 적용한다.
- auto: 정규식으로 검사할 수 있는 항목
- llm : 문항+해설을 읽혀 위반 항목만 보고하게 한다 (12문항씩 묶음)
사용: python3 tools/checklist/validate.py auto|llm|report
"""
import json, re, sys, pathlib, random, collections, concurrent.futures as cf
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools/gen")); sys.path.insert(0, str(ROOT / "tools/checklist"))
from common import llm
from checklist_v0 import ITEMS, CATS
K = ROOT / "data/processed/killer"; OUT = K / "checklist/validate"; OUT.mkdir(parents=True, exist_ok=True)
R = [json.loads(l) for l in open(K / "killers.jsonl")]
B = 12


def strip_math(s):
    return re.sub(r"\$[^$]*\$", " ", s)


def auto():
    res = {}
    for r in R:
        p, ch = r["problem"], " ".join(r.get("choices") or [])
        txt = strip_math(p); v = []
        labs = sorted(set(re.findall(r"\((가|나|다|라|마|바)\)", p)))
        is_blank = "과정이다" in p or "알맞은" in p
        if re.search(r"\((라|마|바)\)", p) and not is_blank: v.append(("E1", "(라) 이상 라벨"))
        if re.search(r"(?:^|\n)\s*(?:\(1\)|①|i\))", p): v.append(("E1", "다른 라벨 형식"))
        if len(labs) == 1 and not is_blank: v.append(("E2", f"라벨 1개 {labs}"))
        if re.search(r"\\forall|\\exists|\\Rightarrow|\\Leftrightarrow|\\land|\\lor|\\mathbb\{[RNZ]\}|\\lfloor|\\max|\\min|\bmod\b|∀|∃|⇒|ℝ", p + ch):
            v.append(("C1", "논리·특수 기호"))
        if re.search(r"\\frac\{d[a-z]?\}\{d[a-z]\}|\\frac\{d\}\{d|dy/dx", p): v.append(("C2", "라이프니츠 표기"))
        if re.search(r"\^\{?\\circ\}?|°", p + ch) and not re.search(r"\\circ\s*[a-zA-Z(]|\\circ\s*\\", p): v.append(("C3", "° 단위"))
        if re.search(r"(?<![\d.])\d+\.\d+", strip_math(p) + " " + " ".join(re.findall(r"\$([^$]*)\$", p + ch))) and "표" not in p and "계산한다" not in p:
            v.append(("C4", "소수 표기"))
        if re.search(r"\\log_\{?e\}?", p + ch): v.append(("C5", "log_e"))
        if re.search(r"최대값|최소값|극대값|극소값|꼭지점", p): v.append(("C11", "비표준 표기"))
        if re.search(r"만족하(?:는|고|며|면|여|지|ㄴ|도)|만족한다", txt): v.append(("D1", "'만족하다'"))
        last = re.sub(r"\(단,[^)]*\)", "", p.split("[4점]")[0]).strip()
        if r["type"] == "short" and not re.search(r"구하시오\.?\s*$", last) and "다음 조건을 만족시키는" not in p:
            v.append(("D3", "단답 종결 '구하시오' 아님: …" + last[-25:]))
        if r["type"] == "choice" and not re.search(r"\?\s*$", last) and "다음 조건을 만족시키는" not in p:
            v.append(("D3", "객관식 종결 '?' 아님: …" + last[-25:]))
        if "[4점]" not in p: v.append(("H1", "[4점] 없음"))
        if r["type"] == "short" and not (isinstance(r["answer"], int) and 1 <= r["answer"] <= 999): v.append(("H3", f"정답 {r['answer']}"))
        if r["type"] == "choice" and len(r.get("choices") or []) != 5: v.append(("H5", f"선택지 {len(r.get('choices') or [])}개"))
        res[r["id"]] = v
    (OUT / "auto.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
    c = collections.Counter(x[0] for v in res.values() for x in v)
    print("auto 위반:", dict(c))
    for k in c:
        print(k, [(i, x[1]) for i, v in res.items() for x in v if x[0] == k][:6])


def pack(r):
    sol = K / "problems" / r["id"] / "solution.md"
    s = f"### [{r['id']}] {r['subject']} {r['number']}번 · {r.get('unit')} · {'객관식' if r['type']=='choice' else '단답형'} · 정답 {r['answer']}\n{r['problem']}\n"
    if r.get("choices"): s += "선택지: " + " / ".join(r["choices"]) + "\n"
    if r.get("has_figure"): s += f"[그림 설명(OCR 작업자가 쓴 것)] {r.get('figure_description','')}\n"
    if sol.exists(): s += "\n[해설]\n" + sol.read_text()[:3500] + "\n"
    return s


def fmt_items():
    out = []
    for c, name in CATS.items():
        out.append(f"\n## {c}. {name}")
        for it in ITEMS:
            if it["cat"] != c: continue
            lv = "하드" if it["level"] == "H" else f"소프트({it['pri']})"
            out.append(f"- **{it['id']}** [{lv} · 적용: {it['applies']}] {it['q']}\n  - 통과: {it['pass_']}\n  - 위반: {it['fail']}")
    return "\n".join(out)


PROMPT = """당신은 평가원 수능 수학 출제·검토 위원이다. 아래 **문항 검수 체크리스트 v0**를 실제 평가원 킬러 기출에 적용해, 체크리스트가 제대로 만들어졌는지 검증한다.

## 검증의 목적
- 하드 항목은 평가원 기출이라면 거의 모두 지켜야 한다. 기출이 하드 항목을 위반한다면 그 항목이 잘못 정의되었거나 너무 빡빡하다는 뜻이다. 이를 찾아내는 것이 목적이다.
- 소프트 항목은 기출이 얼마나 지키는지 비율을 재려는 것이다.
- 그러므로 **기출이라고 봐주지 말고 문자 그대로 엄격하게 판정하라.** 위반이면 위반이다. 다만 판정 기준에 정확히 해당할 때만 위반으로 표시한다.

## 판정 규칙
- 교육과정 항목(A)은 **그 기출이 출제된 시점의 교육과정**으로 판정한다(2021학년도 이전 가/나형, 2022학년도 이후 공통/선택).
- K1, K2(독창성)는 기출에 적용하지 않는다.
- 문항 텍스트는 OCR로 옮긴 것이다. 표기 문제가 OCR 오류로 보이면 위반 대신 `OCR`로 표시한다.
- 해설은 우리가 작성한 것이다. 해설의 풀이 방식이 아니라 **문항이 요구하는 풀이**를 기준으로 판정한다.
- 적용 조건에 해당하지 않는 항목은 판정하지 않는다.
- 각 문항마다 **위반한 항목만** 적는다. 하드 위반은 빠짐없이 적는다. 소프트 위반은 분명한 것만 적는다.
- 판정이 애매한 경계 사례(항목 정의를 고치면 해결될 사례)는 `경계`로 표시하고 어떻게 고치면 좋을지 적는다.
- 각 문항의 출제 의도를 한 문장으로 쓴다(I1 판정 근거).

# 체크리스트 v0
{items}

# 문항
{problems}

출력: ```json {{"results": [{{"id": "문항 id", "출제의도": "~을 이용하여 ~을 구할 수 있는가?", "위반": [{{"c": "항목 id", "종류": "위반|경계|OCR", "근거": "구체적으로 한두 문장", "수정제안": "항목 정의를 이렇게 고치면 됨 (경계일 때)"}}]}}, ...]}} ```"""


def run_llm():
    rs = R[:]; random.Random(11).shuffle(rs)
    bs = [rs[i:i + B] for i in range(0, len(rs), B)]
    items = fmt_items()
    def go(i):
        f = OUT / f"llm_{i:02d}.json"
        if f.exists(): return i, 0
        obj, cost, _ = llm(PROMPT.format(items=items, problems="\n\n".join(pack(r) for r in bs[i])))
        if "results" not in obj: raise RuntimeError(f"batch {i} 형식 오류")
        obj["ids"] = [r["id"] for r in bs[i]]; obj["cost"] = cost
        f.write_text(json.dumps(obj, ensure_ascii=False, indent=1)); return i, cost
    with cf.ThreadPoolExecutor(6) as ex:
        futs = [ex.submit(go, i) for i in range(len(bs))]
        for fu in cf.as_completed(futs):
            try: i, c = fu.result(); print("batch", i, f"${c:.2f}", flush=True)
            except Exception as e: print("ERR", e, flush=True)


if __name__ == "__main__":
    {"auto": auto, "llm": run_llm}[sys.argv[1]]()
