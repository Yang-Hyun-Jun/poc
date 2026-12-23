"""에이전틱 생성 실험: 우리 개념 정의를 주고 Claude Code(헤드리스)에게 문항 하나를 열린 반복으로 만들게 한다.

python3 tools/agent/run.py <이름> --base <베이스 id> [--budget 30] [--prep-only]
작업 폴더: data/processed/killer/agent/<과목>_<이름>/  (GUIDE.md, TASK.md, db.py, critic.py, out/)
실행 기록: transcript.jsonl (stream-json), critic_log.jsonl. 판정 프롬프트는 파이프라인 것을 그대로 쓴다(critic.py).
"""
import json, os, sys, shutil, argparse, pathlib, subprocess, time
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "tools/gen")]
import prompts as PR
import subjects as SUBJ
from common import base_pack, MODEL
import pool

ap = argparse.ArgumentParser(); ap.add_argument("name"); ap.add_argument("--base", required=True)
ap.add_argument("--budget", type=float, default=30); ap.add_argument("--prep-only", action="store_true"); a = ap.parse_args()
WS = ROOT / "data/processed/killer/agent" / f"{SUBJ.CODE}_{a.name}"
LOG = WS.parent / f"{WS.name}.transcript.jsonl"  # 실행 기록은 작업 폴더 밖에 둔다(에이전트가 읽지 않게)
if LOG.exists(): sys.exit(f"이미 있음: {LOG}")
(WS / "out").mkdir(parents=True, exist_ok=True); (WS / "work").mkdir(exist_ok=True)
for f in ("db.py", "critic.py"): shutil.copy(ROOT / "tools/agent" / f, WS / f)
json.dump({"root": str(ROOT), "subject": SUBJ.CODE, "db": str(SUBJ.DB), "base": a.base}, open(WS / "config.json", "w"), ensure_ascii=False, indent=1)

bp = base_pack(a.base); V = pool.derived_vars(bp)
part = lambda n, **kw: PR.render(n, **kw).strip()
guide = "\n\n".join([
    "# 출제 가이드 (반드시 따른다)",
    part("common/no_geo"), part("common/derived_def"), part("common/hid_def"), part("common/hid_good"),
    part("common/novelty"), part("common/surface"), part("draft/base_logic", **V),
    "## 부록 A. 파생 대상 후보 형식 (critic.py derived에 넘길 때)", part("draft/derived_cand_fmt"),
    "## 부록 B. 숨은 조건 후보 형식 (critic.py hidden에 넘길 때)", part("draft/hidden_cand_fmt"),
    "## 부록 C. 미지 대상 형식", part("draft/2_unknown_fmt"),
])
(WS / "GUIDE.md").write_text(guide + "\n")
task = f"""# 과제
베이스 문항 **{a.base}**와 **논리는 같고 겉보기는 완전히 새로운** {SUBJ.NAME} 킬러 문항 1개를 만든다. 자리: {SUBJ.S['slot']}.
개념 정의는 GUIDE.md에 있다. 모든 판단은 그 정의를 따른다.

## 쓸 수 있는 것
- `python3 db.py ...`: 기출 DB 조회(읽기 전용). 파생 대상·숨은 조건 검색, 문항 전문, 논리가 같은 기출. 베이스 문항은 원문 없이 논리만 보인다. 사용법은 `python3 db.py`.
- `python3 critic.py derived|hidden <JSON 파일>`: **독립 검토자.** 이 작업을 모르는 새 검토자가 파이프라인의 비평 기준으로 후보를 비평한다. 사용법은 `python3 critic.py`. 최대 **10회** 부른다.
- `python3` (sympy, numpy, scipy): 계산 검증. 스크립트는 work/에 둔다.

작업 폴더 밖의 파일은 읽지 않는다. 기출 정보는 db.py로만 얻는다.

## 할 일 (순서와 반복은 자유)
1. **파생 대상**: 베이스의 렌즈와 노출 성질을 유지하되, 겉보기(GUIDE의 여섯 축)가 베이스·연결 기출과 전혀 닮지 않게 만든다. 여러 후보를 만들어 critic.py derived로 비평받고 고친다. 다른 기출의 장치를 DB에서 찾아 참고해도 되지만, 논리는 베이스의 것이어야 하고 겉보기는 어떤 기출과도 겹치면 안 된다.
2. **미지 대상**: 파생 대상의 렌즈가 가장 풍부하게 작동하도록 정한다. 숨은 조건 2~3개가 자유도의 대부분을 나눠 정하는 구조가 이상적이다.
3. **숨은 조건**: GUIDE의 정의대로 설계하고 critic.py hidden으로 비평받아 고친다.
4. **조립**: 자유도 정산 → 남은 자유도·갈래만 없애는 직접 조건(숨은 조건의 역할을 대신하면 안 된다) → 모든 갈래를 결정해야 답할 수 있는 묻는 값(1 이상 999 이하 자연수) → 풀이 뼈대(분기·배제 모두) → 발문(평가원 문체, {SUBJ.NAME} 교육과정 표현, 조건 박스 (가)(나) 또는 (가)(나)(다), 그림·표·빈칸 없음).
5. **검증**: python으로 확인한다. 정답, 조건을 만족하는 미지 대상이 존재하고 하나로 정해짐, 각 숨은 조건을 빼면 답이 하나로 정해지지 않음. 틀리면 설계로 돌아간다.
6. **난이도**: 발문만 보는 학생 입장에서 풀이 경로를 점검한다. 숨은 조건을 해석하지 않고 가는 지름길, 수치 대입으로 찍는 길이 있으면 고친다. 베이스보다 쉬우면 안 된다.

## 완성 기준
- 마지막 파생 대상: critic.py에서 베이스_겉보기 빈 목록, 표면겹침 ≤2, 낯섦 ≥4, 계열유지·타당성 true
- 마지막 숨은 조건: 베이스_겉보기 빈 목록, 논리겹침_금지 false, 성립가능성 true
- 5의 검증 통과

## 산출물 (out/)
- `seed.json`: {{"core": ["파생 대상: ...", "숨은 조건: ..."], "spec": "## 미지 대상\\n...\\n\\n## 파생 대상\\n...\\n\\n## 숨은 조건\\n...\\n\\n## 직접 조건\\n...\\n\\n## 묻는 값 / 정답\\n...\\n\\n## 풀이 뼈대\\n1. ...\\n\\n## 분기·배제\\n...\\n\\n## 자유도 정산\\n...", "text": "발문 전체(LaTeX, $...$, [4점] 포함)", "answer": "정답"}}
- `design.json`: 최종 파생 대상(부록 A 형식), 미지 대상(부록 C 형식), 숨은 조건(부록 B 형식)
- `verify.md`: 무엇을 어떻게 계산으로 확인했는지, 결과
- `notes.md`: 시도한 방향, 버린 것과 이유, critic 결과 요약
"""
(WS / "TASK.md").write_text(task)
print("작업 폴더", WS)
if a.prep_only: sys.exit()

cmd = ["claude", "-p", "--model", MODEL, "--output-format", "stream-json", "--verbose", "--setting-sources", "project",
       "--max-budget-usd", str(a.budget), "--permission-mode", "acceptEdits",
       "--tools", "Bash,Read,Write,Edit,Glob,Grep",  # 쓸 수 있는 도구 자체를 이것만으로
       "--allowedTools", "Read", "Write", "Edit", "Glob", "Grep", "Bash(python3:*)", "Bash(ls:*)", "Bash(cat:*)", "Bash(mkdir:*)", "Bash(head:*)", "Bash(wc:*)"]
t = time.time()
with open(LOG, "w") as f:
    r = subprocess.run(cmd, input="작업 폴더의 TASK.md와 GUIDE.md를 읽고 과제를 끝까지 수행하라. 산출물은 out/에 쓴다.", stdout=f, stderr=subprocess.STDOUT, text=True, cwd=WS)
last = [json.loads(l) for l in open(LOG) if l.startswith("{")]
res = next((x for x in reversed(last) if x.get("type") == "result"), {})
crit = [json.loads(l) for l in open(WS / "critic_log.jsonl")] if (WS / "critic_log.jsonl").exists() else []
meta = {"base": a.base, "model": MODEL, "secs": round(time.time() - t), "agent_cost": res.get("total_cost_usd"), "turns": res.get("num_turns"),
        "critic_calls": len(crit), "critic_cost": round(sum(c["cost"] for c in crit), 3), "exit": r.returncode, "stop": res.get("subtype")}
json.dump(meta, open(WS / "meta.json", "w"), ensure_ascii=False, indent=1); print(meta)
