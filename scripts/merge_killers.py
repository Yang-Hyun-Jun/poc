"""OCR 결과 + 후보 메타데이터 병합 -> killers_all.jsonl / killers.jsonl(대수·미적분I·미적분II만)."""
import json, sys, collections
from pathlib import Path
K = Path(sys.argv[1] if len(sys.argv) > 1 else "data/processed/killer")
TARGET = {"대수", "미적분I", "미적분II", "확률과통계"}
cand = {json.loads(l)["id"]: json.loads(l) for l in (K / "candidates.jsonl").read_text().splitlines()}
ocr = {}
for f in sorted((K / "ocr").glob("batch_*.jsonl")):
    for i, l in enumerate(f.read_text().splitlines()):
        if not l.strip(): continue
        try: o = json.loads(l)
        except Exception as e: print("BAD JSON", f.name, i, e); continue
        ocr[o["id"]] = o
# 검수 결과(review/result_*.jsonl)의 수정값을 OCR 위에 덮어쓰기
review = {}
for f in sorted((K / "review").glob("result_*.jsonl")):
    for l in f.read_text().splitlines():
        if l.strip():
            v = json.loads(l); review[v["id"]] = v
for rid, v in review.items():
    if rid in ocr:
        ocr[rid].update(v.get("corrected") or {})
        ocr[rid]["review_status"] = v["status"]; ocr[rid]["review_issues"] = v.get("issues", [])
print(f"reviewed {len(review)}, fixed {sum(v['status'] == 'fix' for v in review.values())}")
missing = sorted(set(cand) - set(ocr)); extra = sorted(set(ocr) - set(cand))
print(f"candidates {len(cand)}, ocr {len(ocr)}, missing {len(missing)} {missing[:10]}, extra {extra[:10]}")
allr = []
for cid, c in cand.items():
    o = ocr.get(cid)
    if not o: continue
    # 공식 정답과 선지 형식 일관성 체크
    flag = []
    if c["type"] == "choice" and not o.get("choices"): flag.append("choices_missing")
    if c["type"] == "short" and o.get("choices"): flag.append("unexpected_choices")
    allr.append({**c, **{k: o.get(k) for k in ("problem", "choices", "has_figure", "figure_description",
                 "unit", "topics", "ocr_confidence", "notes", "review_status", "review_issues")}, "flags": flag})
(K / "killers_all.jsonl").write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in allr) + "\n")
# 가·나형 공통 출제 문항 중복 표시 (문제 본문 정규화 비교)
import re
seen = {}
for r in sorted(allr, key=lambda r: r["id"]):
    key = re.sub(r"\s+", "", (r["problem"] or "")).replace("[3점]", "").replace("[4점]", "")
    r["duplicate_of"] = seen.get(key)
    seen.setdefault(key, r["id"])
print("duplicates:", [(r["id"], r["duplicate_of"]) for r in allr if r["duplicate_of"]])
(K / "killers_all.jsonl").write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in allr) + "\n")
sel = [r for r in allr if r["unit"] in TARGET and not r["duplicate_of"]]
(K / "killers.jsonl").write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in sel) + "\n")
print("unit counts (all):", collections.Counter(r["unit"] for r in allr))
print("selected:", len(sel), collections.Counter((r["year"] <= 2021 and "가나형" or "통합", r["unit"]) for r in sel))
print("low confidence:", [r["id"] for r in allr if r["ocr_confidence"] == "low"])
print("flags:", [(r["id"], r["flags"]) for r in allr if r["flags"]])
