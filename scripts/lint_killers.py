"""killers.jsonl 형식 자동 점검."""
import json, re, sys, collections
recs = [json.loads(l) for l in open(sys.argv[1])]
issues = collections.defaultdict(list)
def math_segments(s):
    return re.findall(r"\$\$(.+?)\$\$|\$(.+?)\$", s, re.S)
for r in recs:
    p = r["problem"] or ""; i = r["id"]
    m = re.findall(r"\[(\d)점\]", p)
    if not m: issues[i].append("점수태그 없음")
    elif int(m[-1]) != r["score"]: issues[i].append(f"점수 불일치 text={m[-1]} official={r['score']}")
    if p.replace("$$", "").count("$") % 2: issues[i].append("$ 홀수")
    for a, b in math_segments(p) + [(c, "") for c in (r["choices"] or [])]:
        seg = a or b
        if seg.count("{") - seg.count("\\{") != seg.count("}") - seg.count("\\}"):
            issues[i].append(f"중괄호 불균형: {seg[:60]}")
        if seg.count("\\left") != seg.count("\\right"):
            issues[i].append(f"left/right 불균형: {seg[:60]}")
    if r["type"] == "choice" and (not r["choices"] or len(r["choices"]) != 5): issues[i].append("선지 5개 아님")
    if r["type"] == "short" and r["choices"]: issues[i].append("단답형인데 선지 있음")
    if r["has_figure"] != bool(r["figure_description"]): issues[i].append("그림 플래그/설명 불일치")
    if re.search(r"[①②③④⑤]", p): issues[i].append("본문에 선지 기호 잔존")
    if re.match(r"\s*\d{1,2}\.", p): issues[i].append("문항번호 잔존")
    if len(p) < 40: issues[i].append(f"본문 너무 짧음({len(p)})")
    if re.search(r"[^\x00-\x7F가-힣ㄱ-ㅎ\s①-⑤∠°·…×÷≤≥≠→←↔∞πθαβγδσμλ′″▢□◺◡（）「」『』〈〉《》·ㆍ‘’“”−–—]", p):
        odd = set(re.findall(r"[^\x00-\x7F가-힣ㄱ-ㅎ\s]", p)); issues[i].append(f"특수문자 {''.join(sorted(odd))}")
print(f"{len(recs)} records, {len(issues)} with issues")
for i, v in issues.items(): print(i, "|", "; ".join(v))
