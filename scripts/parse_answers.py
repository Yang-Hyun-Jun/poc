"""KICE 수학 정답표 PDF -> answers.jsonl (홀수형 기준).
검증: 과목별 문항 수(30) 와 배점 합(100) 확인."""
import json, re, subprocess, sys
from pathlib import Path

RAW = Path(sys.argv[1]); OUT = Path(sys.argv[2])
CIRC = {"①": 1, "②": 2, "③": 3, "④": 4, "⑤": 5}
TRIP = re.compile(r"(\d{1,2})\s+([①②③④⑤]|\d{1,3})\s+([234])(?=\s|$)")

# 이미지 PDF(2025 수능)는 수동 입력: (번호, 정답, 배점)
MANUAL = {
 (2025, "수능"): {
  "공통": "1 ⑤ 2|2 ④ 2|3 ⑤ 3|4 ② 3|5 ④ 3|6 ⑤ 3|7 ③ 3|8 ① 3|9 ④ 4|10 ③ 4|11 ② 4|12 ① 4|13 ⑤ 4|14 ④ 4|15 ② 4|16 7 3|17 33 3|18 96 3|19 41 3|20 36 4|21 16 4|22 64 4",
  "확률과 통계": "23 ⑤ 2|24 ③ 3|25 ① 3|26 ③ 3|27 ③ 3|28 ② 4|29 25 4|30 19 4",
  "미적분": "23 ③ 2|24 ④ 3|25 ② 3|26 ① 3|27 ① 3|28 ② 4|29 25 4|30 17 4",
  "기하": "23 ③ 2|24 ④ 3|25 ③ 3|26 ① 3|27 ① 3|28 ④ 4|29 107 4|30 316 4"}}

def pages(pdf):
    n = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout).group(1))
    for p in range(1, n + 1):
        yield subprocess.run(["pdftotext", "-layout", "-f", str(p), "-l", str(p), pdf, "-"], capture_output=True, text=True).stdout

def conv(a):
    return (CIRC[a], "choice") if a in CIRC else (int(a), "short")

def rec(y, exam, subj, n, a, s, src):
    ans, typ = conv(a)
    return {"id": f"{y}-{exam}-{subj}-{int(n):02d}", "year": y, "exam": exam, "subject": subj,
            "number": int(n), "answer": ans, "type": typ, "score": int(s), "answer_src": src}

out = []
for pdf in sorted(list(RAW.glob("*/*정답표*.pdf")) + list(RAW.glob("*/*답안지*.pdf"))):
    y, exam = pdf.parent.name.split("_"); y = int(y)
    if (y, exam) in MANUAL:
        for subj, s in MANUAL[(y, exam)].items():
            for t in s.split("|"):
                out.append(rec(y, exam, subj, *t.split(), str(pdf.relative_to(RAW))))
        continue
    for txt in pages(str(pdf)):
        head = "\n".join(txt.splitlines()[:8])
        if "짝수" in head: continue
        m = re.search(r"\(\s*([가나])형\s*\)", head) or re.search(r"([가나])형", pdf.name)
        integrated = "공통" in txt
        for line in txt.splitlines():
            trips = TRIP.findall(line)
            if not trips: continue
            if integrated:
                subs = ["공통", "공통", "확률과 통계", "미적분", "기하"][: len(trips)]
                if len(trips) == 3: subs = ["확률과 통계", "미적분", "기하"]  # 안전장치
            else:
                subs = [f"{m.group(1)}형"] * len(trips)
            for subj, (n, a, s) in zip(subs, trips):
                out.append(rec(y, exam, subj, n, a, s, str(pdf.relative_to(RAW))))

# 중복 제거 + 검증
uniq = {r["id"]: r for r in out}
recs = sorted(uniq.values(), key=lambda r: (r["year"], ["6월", "9월", "수능"].index(r["exam"]), r["subject"], r["number"]))
groups = {}
for r in recs: groups.setdefault((r["year"], r["exam"]), {}).setdefault(r["subject"], []).append(r)
bad = 0
for (y, e), subs in groups.items():
    if "공통" in subs:
        com = subs["공통"]
        for k in ("확률과 통계", "미적분", "기하"):
            tot = com + subs.get(k, [])
            ok = len(tot) == 30 and sum(r["score"] for r in tot) == 100
            bad += not ok
            if not ok: print("CHECK FAIL", y, e, k, len(tot), sum(r["score"] for r in tot))
    else:
        for k, v in subs.items():
            ok = len(v) == 30 and sum(r["score"] for r in v) == 100
            bad += not ok
            if not ok: print("CHECK FAIL", y, e, k, len(v), sum(r["score"] for r in v))
    print(y, e, {k: len(v) for k, v in subs.items()})
OUT.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in recs) + "\n")
print(f"total {len(recs)} records, {len(groups)} exams, failures {bad}")
