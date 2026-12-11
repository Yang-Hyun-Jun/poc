"""1단계: 킬러 기출 343문항(문제+해설)을 묶음으로 읽혀 '출제 관행·금기·지향' 관찰을 뽑는다.
사용: python3 tools/checklist/mine.py  (이미 끝난 묶음은 건너뜀)"""
import json, random, pathlib, sys, concurrent.futures as cf
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools/gen"))
from common import llm
K = ROOT / "data/processed/killer"; OUT = K / "checklist/mine"; OUT.mkdir(parents=True, exist_ok=True)
NB = 12

def pack(r):
    sol = (K / "problems" / r["id"] / "solution.md")
    s = f"### [{r['id']}] {r['subject']} {r['number']}번 · {r.get('unit')} · {'객관식' if r['type']=='choice' else '단답형'} · 정답 {r['answer']}\n{r['problem']}\n"
    if r.get("choices"): s += "선택지: " + " / ".join(r["choices"]) + "\n"
    if r.get("has_figure"): s += f"[그림 설명] {r.get('figure_description','')}\n"
    if sol.exists(): s += "\n[해설]\n" + sol.read_text()[:3500] + "\n"
    return s

PROMPT = """당신은 평가원 수능 수학 출제·검토 경험이 많은 전문가다. 아래는 2017~2027학년도 평가원 모의평가·수능의 **킬러 문항(4점, 고난도)** 일부와 해설이다.

목표: 새로 만든 킬러 문항을 검수할 **과목 공통 체크리스트**를 만들기 위해, 이 기출들이 **예외 없이 지키는 출제 관행(하드 제약 후보)** 과 **대체로 지향하는 성질(소프트 제약 후보)**, 그리고 **절대 하지 않는 것(금기)** 을 관찰해 뽑는다.

관찰할 영역(이 밖의 것도 좋다):
1. 교육과정·과목·단원: 쓰는 함수 종류, 개념, 기호·노테이션(예: lim 표기, 구간 표기, 집합 표기, 합성·역함수 표기), 쓰지 않는 개념
2. 발문 문장: 정의 방식("~라 하자", "~에 대하여"), 조건 제시 문형, 묻는 문형("~의 값을 구하시오", "~의 값은?"), 단서 "(단, ...)" 사용, 모호성 회피 장치(예: "서로 다른", "최고차항의 계수가", 정의역 명시)
3. 조건 제시: (가)(나)(다) 박스 사용, 조건 수, 조건 간 관계, 직접 조건 vs 숨은 조건, 조건의 역할
4. 미지 대상 설정: 미지 함수 종류·차수·계수 명시, 미지 상수 수, 자유도와 조건 수의 관계
5. 정답·출력 형식: 단답형 정답 범위(자연수, 0~999), p/q 형식, 객관식 5지 구성, 묻는 값의 성격
6. 사고 과정: 해석→추론→분기→배제→계산의 흐름, 경우 나누기의 수, 계산량의 비중, 핵심 아이디어 수
7. 그림·표 사용, 길이, 정의된 함수·기호의 수
8. 수학적 엄밀성: 정의가 잘 되는 장치, 존재성·유일성 보장 장치

규칙:
- 관찰마다 **이 묶음에서 그것을 따르는 문항 수 / 해당 문항 수**와 근거 문항 id 2~5개를 붙인다.
- **반례**(그 관행을 깨는 기출)가 있으면 반드시 id와 함께 적는다. 반례가 있으면 하드 제약 후보가 아니다.
- 관찰은 **검사 가능한 문장**으로 쓴다(예: "조건 박스의 조건은 최대 3개 (가)(나)(다)이다").
- 수학 과목 특유의 것이 아닌, **과목 공통으로 적용 가능한 것**을 우선하되, 과목 특이 관찰도 `과목` 필드에 표시해 남긴다.
- 30~60개 관찰을 낸다.

{problems}

출력: ```json {{"observations": [{{"영역": "...", "관찰": "...", "종류": "관행|금기|지향", "따름": "n/m", "근거": ["id", ...], "반례": [{{"id": "...", "내용": "..."}}], "과목": "공통|미적분I|미적분II|대수|확률과통계"}}, ...]}} ```"""

def main():
    R = [json.loads(l) for l in open(K / "killers.jsonl")]
    random.Random(7).shuffle(R)
    bs = [R[i::NB] for i in range(NB)]
    def run(i):
        f = OUT / f"batch_{i:02d}.json"
        if f.exists(): return i, 0
        obj, cost, _ = llm(PROMPT.format(problems="\n\n".join(pack(r) for r in bs[i])))
        obj["ids"] = [r["id"] for r in bs[i]]; obj["cost"] = cost
        f.write_text(json.dumps(obj, ensure_ascii=False, indent=1)); return i, cost
    with cf.ThreadPoolExecutor(6) as ex:
        for i, c in ex.map(run, range(NB)): print("batch", i, f"${c:.2f}", flush=True)

if __name__ == "__main__": main()
