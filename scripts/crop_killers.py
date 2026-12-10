"""킬러 후보 문항을 문제지 PDF에서 문항별 PNG로 잘라낸다.
usage: crop_killers.py RAW_DIR answers.jsonl OUT_DIR"""
import json, re, subprocess, sys
from pathlib import Path

RAW, ANS, OUT = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
DPI = 170
WORD = re.compile(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)</word>')
PAGE = re.compile(r'<page width="([\d.]+)" height="([\d.]+)">(.*?)</page>', re.S)

def wide(r):
    n, s = r["number"], r["subject"]
    if s in ("가형", "나형"): return n in (20, 21, 28, 29, 30)
    if s == "공통": return n in (13, 14, 15, 20, 21, 22)
    if s in ("미적분", "확률과 통계"): return n in (28, 29, 30)
    return False

def layout(pdf):
    """-> {(section, number): (page, x0, y0, x1, y1)} (pt 단위), 홀수형만."""
    xml = subprocess.run(["pdftotext", "-bbox", pdf, "-"], capture_output=True, text=True).stdout
    res, section = {}, "공통"
    for pno, (w, h, body) in enumerate(PAGE.findall(xml), 1):
        w, h = float(w), float(h)
        words = [(float(a), float(b), float(c), float(d), t) for a, b, c, d, t in WORD.findall(body)]
        top = " ".join(t for x0, y0, x1, y1, t in words if y0 < h * 0.2)
        if "짝수형" in top: continue
        nums = [(x0, y0, int(t[:-1])) for x0, y0, x1, y1, t in words
                if re.fullmatch(r"\d{1,2}\.", t) and (abs(x0 - 87.9) < 15 or abs(x0 - w / 2 - 15.6) < 15)]
        if not nums: continue
        if any(n <= 22 for _, _, n in nums): section = "공통"
        elif "(확률과" in top: section = "확률과 통계"
        elif "(미적분)" in top or "미적분)" in top: section = "미적분"
        elif "(기하)" in top: section = "기하"
        foot = [y0 for x0, y0, x1, y1, t in words if "저작권" in t]
        bottom = (min(foot) - 25) if foot else h * 0.9
        boxes = [(x0, y0) for x0, y0, x1, y1, t in words if t == "사항" or t.endswith("확인사항")]
        for col in (0, 1):
            cn = sorted([(y0, n) for x0, y0, n in nums if (x0 > w / 2) == bool(col)])
            for i, (y0, n) in enumerate(cn):
                y1 = cn[i + 1][0] - 8 if i + 1 < len(cn) else bottom
                cut = [by for bx, by in boxes if (bx > w / 2) == bool(col) and y0 < by < y1]
                if cut: y1 = min(cut) - 25
                x0 = 70 if col == 0 else w / 2 + 8
                x1 = w / 2 - 4 if col == 0 else w - 55
                res[(section, n)] = (pno, x0, y0 - 8, x1, y1)
    return res

def trim(pdf, p, x0, y0, x1, y1):
    """저해상도 그레이 렌더로 아래쪽 빈 여백 제거."""
    lo = 36; k = lo / 72
    pgm = subprocess.run(["pdftoppm", "-r", str(lo), "-f", str(p), "-l", str(p), "-gray", "-singlefile",
                          "-x", str(int(x0 * k)), "-y", str(int(y0 * k)), "-W", str(int((x1 - x0) * k)),
                          "-H", str(int((y1 - y0) * k)), pdf], capture_output=True).stdout
    parts = pgm.split(b"\n", 3); W, H = map(int, parts[1].split()); px = parts[3]
    last = 0
    for r in range(H):
        m = int(W * 0.08)
        if min(px[r * W + m:(r + 1) * W - m]) < 200: last = r
    return min(y1, y0 + (last + 3) / k)

def main():
    recs = [json.loads(l) for l in ANS.read_text().splitlines()]
    cands = [r for r in recs if wide(r)]
    (OUT / "images").mkdir(parents=True, exist_ok=True)
    cache, out, miss = {}, [], []
    for r in cands:
        pdf = str(RAW / r["problem_pdf"])
        if pdf not in cache: cache[pdf] = layout(pdf)
        sec = r["subject"] if r["subject"] in ("공통", "미적분", "확률과 통계") else "공통"  # 가/나형 단일 문제지
        box = cache[pdf].get((sec, r["number"]))
        if not box: miss.append(r["id"]); continue
        p, x0, y0, x1, y1 = box; k = DPI / 72
        y1 = trim(pdf, p, x0, y0, x1, y1)
        img = OUT / "images" / f'{r["id"].replace(" ", "")}'
        subprocess.run(["pdftoppm", "-r", str(DPI), "-f", str(p), "-l", str(p), "-png", "-singlefile",
                        "-x", str(int(x0 * k)), "-y", str(int(y0 * k)), "-W", str(int((x1 - x0) * k)),
                        "-H", str(int((y1 - y0) * k)), pdf, str(img)], check=True)
        out.append({**r, "image": str(img.relative_to(OUT)) + ".png", "page": p})
    (OUT / "candidates.jsonl").write_text("\n".join(json.dumps(o, ensure_ascii=False) for o in out) + "\n")
    print(f"cropped {len(out)} / {len(cands)}; missing {len(miss)}: {miss[:20]}")

main()
