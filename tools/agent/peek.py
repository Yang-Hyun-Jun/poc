"""에이전트 실행 기록 요약: python3 tools/agent/peek.py <작업 폴더> [--all]"""
import json, sys
d = sys.argv[1]; allx = "--all" in sys.argv
for l in open(d if d.endswith(".jsonl") else f"{d}.transcript.jsonl"):
    if not l.startswith("{"): print("RAW", l[:200]); continue
    x = json.loads(l); t = x.get("type")
    if t == "system" and x.get("subtype") == "init": print("init tools:", x.get("tools"), "| model", x.get("model"))
    elif t == "assistant":
        for c in x["message"]["content"]:
            if c["type"] == "tool_use": print("  TOOL", c["name"], str(c["input"])[:140].replace("\n", " "))
            elif c["type"] == "text" and c["text"].strip(): print("  TEXT", c["text"][:200].replace("\n", " "))
    elif t == "user":
        for c in x["message"].get("content", []):
            if isinstance(c, dict) and c.get("type") == "tool_result" and (c.get("is_error") or allx): print("  RES" + (" ERR" if c.get("is_error") else ""), str(c.get("content"))[:200].replace("\n", " "))
    elif t == "result": print("RESULT", x.get("subtype"), x.get("total_cost_usd"), x.get("num_turns"))
