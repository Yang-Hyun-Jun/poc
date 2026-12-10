"""KICE(suneung.re.kr) 수학 기출문제·정답표 PDF 다운로더.
수능(boardID=1500234), 모의평가 6월/9월(boardID=1500236), 2017~2027학년도.
"""
import json, re, sys, time, urllib.parse, urllib.request
from pathlib import Path

BASE = "https://www.suneung.re.kr"
UA = {"User-Agent": "Mozilla/5.0"}
OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "data/raw/kice")
YEARS = range(2017, 2028)

def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read(), r.headers

def html(url):
    return get(url)[0].decode("utf-8", "ignore")

def rows(board, params):
    q = urllib.parse.urlencode({"boardID": board, "m": "0403", "s": "suneung", **params})
    s = html(f"{BASE}/boardCnts/list.do?{q}")
    t = s[s.find("<tbody"): s.find("</tbody>")]
    for tr in re.findall(r"<tr.*?</tr>", t, re.S):
        m = re.search(r"goView\('(\d+)','(\d+)'", tr)
        if m:
            yield m.group(2), re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", tr)).strip()

def files(board, seq):
    s = html(f"{BASE}/boardCnts/view.do?boardID={board}&boardSeq={seq}&lev=0&m=0403&s=suneung")
    return re.findall(r"fileDown\.do\?fileSeq=([0-9a-f]+)'[^>]*>([^<]+)", s)

def main():
    manifest = []
    jobs = []
    for y in YEARS:
        jobs.append(("1500234", {"C01": y, "C02": "수학"}, y, "수능"))
        for mon in ("6월", "9월"):
            jobs.append(("1500236", {"C01": y, "C02": mon, "C03": "수학"}, y, mon))
    for board, params, y, exam in jobs:
        found = list(rows(board, params))
        if not found:
            print(f"[miss] {y} {exam}"); manifest.append({"year": y, "exam": exam, "status": "missing"}); continue
        for seq, title in found:
            for fseq, fname in files(board, seq):
                fname = fname.strip()
                d = OUT / f"{y}_{exam}"
                d.mkdir(parents=True, exist_ok=True)
                p = d / re.sub(r"[/\\:]", "_", fname)
                if not p.exists():
                    data, _ = get(f"{BASE}/boardCnts/fileDown.do?fileSeq={fseq}")
                    p.write_bytes(data); time.sleep(0.5)
                print(f"[ok] {y} {exam} {fname} ({p.stat().st_size//1024}KB)")
                manifest.append({"year": y, "exam": exam, "title": title, "file": str(p), "boardSeq": seq})
    (OUT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1))

if __name__ == "__main__":
    main()
