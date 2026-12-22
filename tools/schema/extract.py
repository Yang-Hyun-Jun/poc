"""킬러 문항 스키마(v0.3) 추출. 과목은 환경변수 SUBJECT로 고른다.

  SUBJECT=calc2 python3 tools/schema/extract.py inputs     # killers.jsonl + 기준 풀이 → <스키마폴더>/input_K.jsonl (10문항씩)
  SUBJECT=calc2 python3 tools/schema/extract.py run        # 문항 1개당 LLM 1회 → parts/<id>.json (있으면 건너뜀)
  SUBJECT=calc2 python3 tools/schema/extract.py merge      # → result_K.jsonl, all.jsonl

미적분I(schema_v03)은 에이전트가 INSTRUCTIONS.md를 읽고 직접 추출했다. 이 스크립트는 같은 지침·정의·예시를 프롬프트로 넣어 문항 단위로 호출한다. 프롬프트: prompts/db/extract (추출 지침은 INSTRUCTIONS.md의 '출력 형식~칸별 규칙'을 prompts/db/extract_rules 로 옮김).
"""
import json, sys, re, pathlib, concurrent.futures as cf
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools")); sys.path.insert(0, str(ROOT / "tools/gen"))
import subjects as SUBJ
from common import llm
import prompts as PR  # 프롬프트 원본: prompts/db/extract, prompts/db/extract_rules (언어: PROMPT_LANG=ko|en)

K = ROOT / "data/processed/killer"
SD = SUBJ.SD; PARTS = SD / "parts"
FIELDS = ["id", "year", "exam", "subject", "number", "score", "answer", "problem", "choices", "figure_description"]


def inputs():
    SD.mkdir(parents=True, exist_ok=True)
    R = [json.loads(l) for l in open(K / "killers.jsonl")]
    R = sorted([r for r in R if r.get("unit") == SUBJ.UNIT and not r.get("duplicate_of")], key=lambda r: r["id"])
    rows = []
    for r in R:
        sol = K / "problems" / r["id"] / "solution.md"
        rows.append({**{f: r.get(f) for f in FIELDS}, "solution": sol.read_text() if sol.exists() else None})
    for i in range(0, len(rows), 10):
        with open(SD / f"input_{i // 10}.jsonl", "w") as f:
            for x in rows[i:i + 10]: f.write(json.dumps(x, ensure_ascii=False) + "\n")
    print(len(rows), "문항,", sum(x["solution"] is None for x in rows), "풀이 없음")


def prompt(x):
    """문항 하나의 추출 프롬프트. 스키마 정의 문서와 상세 예시는 docs/ 의 원문을 입력 데이터로 넣는다."""
    return PR.render("db/extract", schema_doc=(ROOT / "docs/atom_schema.md").read_text().split("\n## 부록 B")[0].rstrip() + "\n",
                     examples_doc=(ROOT / "docs/atom_examples_calc2_extract.md").read_text(),
                     problem=json.dumps(x, ensure_ascii=False, indent=1))


def run():
    PARTS.mkdir(exist_ok=True)
    todo = [json.loads(l) for f in SUBJ.inputs() for l in open(f)]
    todo = [x for x in todo if not (PARTS / f"{x['id']}.json").exists()]
    print("할 문항", len(todo), flush=True)
    tot = 0.0
    def one(x):
        p = prompt(x)
        for _ in range(2):
            obj, c, _t = llm(p)
            if isinstance(obj, dict) and obj.get("id") == x["id"] and "derived" in obj:
                (PARTS / f"{x['id']}.json").write_text(json.dumps(obj, ensure_ascii=False, indent=1)); return x["id"], "ok", c
        return x["id"], "FAILED", c
    with cf.ThreadPoolExecutor(8) as ex:
        for i, (pid, st, c) in enumerate(ex.map(one, todo)):
            tot += c; print(i + 1, pid, st, f"${c:.2f}", f"total ${tot:.2f}", flush=True)


def merge():
    allf = open(SD / "all.jsonl", "w"); miss = []
    for f in SUBJ.inputs():
        k = f.stem.split("_")[1]
        with open(SD / f"result_{k}.jsonl", "w") as out:
            for l in open(f):
                pid = json.loads(l)["id"]; p = PARTS / f"{pid}.json"
                if not p.exists(): miss.append(pid); continue
                s = json.dumps(json.load(open(p)), ensure_ascii=False)
                out.write(s + "\n"); allf.write(s + "\n")
    allf.close(); print("빠진 문항", miss)


if __name__ == "__main__":
    {"inputs": inputs, "run": run, "merge": merge}[sys.argv[1]]()
