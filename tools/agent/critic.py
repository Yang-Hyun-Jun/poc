"""독립 검토자: 파이프라인의 비평 프롬프트를 맥락 없는 새 Opus 호출로 돌린다.

  python3 critic.py derived <후보 JSON 파일>   파생 대상 후보 목록(derived_cand 형식)을 비평 (draft/1_critic)
  python3 critic.py hidden  <JSON 파일>        {"combo": {미지대상, 자유도_합, 파생대상, 렌즈_작동}, "cands": [숨은 조건 후보...]} 를 비평 (draft/3_critic)
결과(JSON)를 출력하고 critic_log.jsonl에 남긴다. 한 번에 약 $0.5, 1~3분.
"""
import json, sys, os, time
WS = os.path.dirname(os.path.abspath(__file__)); CFG = json.load(open(os.path.join(WS, "config.json")))
sys.path[:0] = [os.path.join(CFG["root"], "tools"), os.path.join(CFG["root"], "tools/gen")]
os.environ.setdefault("SUBJECT", CFG["subject"])
import prompts as PR
from common import llm, base_pack
import pool

if len(sys.argv) != 3 or sys.argv[1] not in ("derived", "hidden"): print(__doc__); sys.exit(1)
kind, f = sys.argv[1], sys.argv[2]; x = json.load(open(f)); bp = base_pack(CFG["base"]); J = lambda o: json.dumps(o, ensure_ascii=False, indent=1)
if kind == "derived":
    cands = x if isinstance(x, list) else x.get("candidates", x)
    prompt = PR.render("draft/1_critic", **pool.derived_vars(bp), cands=J(cands))
else:
    prompt = PR.render("draft/3_critic", **pool.hidden_vars(bp, x["combo"]), cands=J(x["cands"]))
t = time.time(); obj, cost, _ = llm(prompt)
with open(os.path.join(WS, "critic_log.jsonl"), "a") as g:
    g.write(json.dumps({"t": time.strftime("%H:%M:%S"), "kind": kind, "file": f, "cost": cost, "secs": round(time.time() - t), "out": obj}, ensure_ascii=False) + "\n")
print(J(obj))
