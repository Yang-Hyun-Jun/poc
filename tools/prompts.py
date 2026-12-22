"""프롬프트 템플릿 로더. 프롬프트 원본은 저장소 루트의 prompts/<이름>.<언어>.md 에 있다.

문법
  {{변수}}           실행 때 채우는 입력 데이터 (없으면 오류)
  {{> 경로}}          다른 프롬프트 파일을 그 자리에 넣는다 (같은 언어). 경로 안의 $변수는 변수 값으로 바뀐다.
  그 밖의 { } 는 글자 그대로다(JSON 예시를 이스케이프 없이 쓴다).

과목 변수 SUBJ_NAME, SUBJ_RANGE, SUBJ_OUT_OF_RANGE 는 자동으로 채운다(과목은 SUBJECT 환경변수 또는 _subject 인자).
언어는 PROMPT_LANG 환경변수(ko|en, 기본 ko) 또는 lang 인자.

    import prompts as PR
    PR.render("draft/1_ideas", base=..., problem=...)
"""
import os, re, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
DIR = ROOT / "prompts"
LANGS = ("ko", "en")
LANG = os.environ.get("PROMPT_LANG", "ko")
VAR = re.compile(r"\{\{([A-Za-z_][A-Za-z0-9_]*)\}\}")
INC = re.compile(r"\{\{>\s*([^}\s]+)\s*\}\}")
INC_LINE = re.compile(r"^[ \t]*\{\{>\s*([^}\s]+)\s*\}\}[ \t]*\n", re.M)


def path(name, lang=None):
    return DIR / f"{name}.{lang or LANG}.md"


def raw(name, lang=None, over=None):
    """파일 내용(끝 줄바꿈 하나 제거). over={'이름.언어': 텍스트}가 있으면 파일 대신 쓴다(툴의 저장 전 편집본)."""
    lang = lang or LANG
    if over and f"{name}.{lang}" in over: return over[f"{name}.{lang}"]
    t = path(name, lang).read_text(encoding="utf-8")
    return t[:-1] if t.endswith("\n") else t


def subject_vars(code=None):
    import subjects as SUBJ
    s = SUBJ.SUBJECTS[code] if code else SUBJ.S
    return {"SUBJ_NAME": s["name"], "SUBJ_RANGE": s["range"], "SUBJ_OUT_OF_RANGE": s["out_of_range"]}


def expand(name, lang=None, vals=None, over=None, _stack=()):
    """{{> ...}} 를 재귀로 펼친 템플릿 (변수는 그대로)."""
    if name in _stack: raise ValueError("순환 포함: " + " → ".join(_stack + (name,)))
    vals = vals or {}
    def inc(m):
        p = re.sub(r"\$(\w+)", lambda v: str(vals[v.group(1)]), m.group(1))
        return expand(p, lang, vals, over, _stack + (name,))
    t = INC_LINE.sub(lambda m: (lambda x: x + "\n" if x else "")(inc(m)), raw(name, lang, over))  # 혼자 있는 줄이 비면 줄째 없앤다
    return INC.sub(inc, t)


def fields(name, lang=None, vals=None, over=None):
    """펼친 템플릿에 쓰인 변수 이름(등장 순서, 중복 제거)."""
    return list(dict.fromkeys(VAR.findall(expand(name, lang, vals, over))))


def includes(name, lang=None, vals=None, over=None):
    """직접·간접으로 포함하는 파일 이름들."""
    out = []
    def walk(n):
        for m in INC.finditer(raw(n, lang, over)):
            p = re.sub(r"\$(\w+)", lambda v: str((vals or {}).get(v.group(1), "$" + v.group(1))), m.group(1))
            if p not in out:
                out.append(p)
                if "$" not in p: walk(p)
    walk(name); return out


def render(name, lang=None, over=None, _subject=None, **vals):
    vals = {**subject_vars(_subject), **vals}
    t = expand(name, lang, vals, over)
    miss = [v for v in dict.fromkeys(VAR.findall(t)) if v not in vals]
    if miss: raise KeyError(f"{name}: 채워지지 않은 변수 {miss}")
    return VAR.sub(lambda m: str(vals[m.group(1)]), t)
