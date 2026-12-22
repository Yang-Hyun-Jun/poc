# prompts/

파이프라인의 모든 LLM 프롬프트 원본. 코드(`tools/prompts.py`)가 실행할 때 이 파일을 읽는다.

- 파일: `<이름>.ko.md`(한국어), `<이름>.en.md`(영어). 언어는 `PROMPT_LANG=ko|en` (기본 ko).
- `{{변수}}`: 실행 때 채우는 입력 데이터. `{{> 경로}}`: 다른 파일을 그 자리에 넣는다(같은 언어, 경로 안의 `$group` 같은 것은 변수 값).
- 그 밖의 `{ }`는 글자 그대로다. JSON 예시를 이스케이프 없이 쓴다.
- 과목 변수 `SUBJ_NAME`, `SUBJ_RANGE`, `SUBJ_OUT_OF_RANGE`는 `tools/subjects.py`에서 자동으로 채운다.
- 출력 JSON의 키와 선택지 값(`통과`, `위반` 등)은 코드가 읽으므로 두 언어 모두 한국어 그대로 둔다.

| 폴더 | 단계 | 쓰는 코드 |
|---|---|---|
| `db/` | 스키마 추출 · 논리 요약 · 후보 검색 · 쌍 판정 | `tools/schema/extract.py`, `tools/similarity/hybrid.py`, `tools/similarity/run_judge.py` |
| `draft/` | ① 파생 대상 · ② 미지 대상 · ③ 숨은 조건 · ⑤ 조립 | `tools/gen/pool.py` |
| `opt/` | 닫힌 최적화 그룹 판정·수정 (`groups/G1~G4/`: 그룹 이름, 수정 범위, 판정 추가 지시) | `tools/opt/loop.py` |
| `common/` | 여러 단계가 포함하는 정의 블록 (낯섦, 파생 대상, 숨은 조건, 기하 금지) | |

편집·시험 실행: `python3 tools/prompt_lab/server.py` → http://127.0.0.1:8765
입력 데이터 샘플 만들기: `SUBJECT=calc2 python3 tools/prompt_lab/samples.py` (calc1도 따로)
