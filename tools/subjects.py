"""과목 설정. 환경변수 SUBJECT로 고른다(기본 calc1).

    SUBJECT=calc2 python3 tools/schema/extract.py ...

각 과목은 자기 스키마 폴더(추출 결과·유사도·DB)와 범위 문구를 갖는다. 나머지 코드는 이 설정만 읽는다.
"""
import os, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
K = ROOT / "data/processed/killer"

SUBJECTS = {
    "calc1": dict(
        name="미적분I", unit="미적분I", slot="공통 21·22번 단답형 4점", dir=K / "schema_v03", db="calc1_killer.sqlite",
        out_of_range="지수·로그·삼각함수, 수열, 미적분II 내용 등",
        range="""- 다항함수 중심의 함수의 극한과 연속, 미분, 적분
- 절댓값, 구간별 정의, 극한 기호, 정적분으로 정의한 함수, 개수 함수 등은 사용 가능하다.""",
    ),
    "calc2": dict(
        name="미적분II", unit="미적분II", slot="선택(미적분) 29·30번 단답형 4점", dir=K / "schema_calc2", db="calc2_killer.sqlite",
        out_of_range="미분방정식, 로피탈 정리, 테일러 전개, 편미분, 확률과 통계·기하 내용 등",
        range="""- 수열의 극한과 급수(등비급수 포함)
- 지수·로그·삼각함수의 극한과 미분, 여러 가지 미분법(합성함수, 역함수, 음함수, 매개변수로 나타낸 함수), 도함수의 활용
- 여러 가지 적분법(치환적분, 부분적분), 정적분으로 정의한 함수, 정적분과 급수의 합
- 선수 과목(미적분I의 다항함수 미분·적분, 대수의 지수·로그·삼각함수·수열)을 도구로 쓸 수 있다.
- 절댓값, 구간별 정의, 극한 기호, 개수 함수 등은 사용 가능하다.""",
    ),
}

CODE = os.environ.get("SUBJECT", "calc1")
S = SUBJECTS[CODE]
NAME, UNIT, SD = S["name"], S["unit"], S["dir"]
DB = SD / S["db"]
SIM = SD / "similarity"


def inputs():
    """스키마 폴더의 input_*.jsonl 전부 (문항 메타 + 기준 풀이)."""
    return sorted(SD.glob("input_*.jsonl"), key=lambda p: int(p.stem.split("_")[1]))
