# 인수인계 (2026-12-10 기준)

수능 수학 킬러 문항 생성 프로젝트입니다. 이 문서만 읽어도 다음 세션에서 이어서 작업할 수 있도록 정리했습니다.

## 1. 지금까지 한 일 (순서대로)

1. **수집**: 2017~2027 평가원 6·9월 모의평가와 수능의 수학 문제 및 정답 → `data/raw/kice`, `data/processed/answers.jsonl`
2. **킬러 크롭과 OCR**: 미적분1·미적분2·대수·확통 343문항, 기하 제외 → `data/processed/killer/problems/<id>/`
   - 문항마다 `original.png`, 렌더링 이미지, 해설이 있습니다.
   - 해설은 EBS 해설 PDF의 **문체만 참고**해 직접 썼습니다. 343문항 모두 정답과 일치합니다.
3. **구조 분석**: 4단계 구조 가설 검토 → `docs/structure_analysis.md`
4. **스키마 v0.3**: `docs/atom_schema.md`
   - 항목: 미지 대상, 주어진 재료, 파생 대상, 숨은 조건, 직접 조건, 분기, 배제, 이산 끝, 단서, 출력
   - 예시: `docs/atom_examples_calc2_detail.md`
5. **스키마 추출**: 미적분I(수학2) 킬러 90문항 → `data/processed/killer/schema_v03/all.jsonl`
   - 뷰어: `schema_v03/viewer.html`
6. **논리 유사도**
   - 정의와 정답 쌍: `docs/similarity_pairs_v0.md`
   - 판정 프롬프트: `schema_v03/similarity/JUDGE_PROMPT.md` (v1.1)
   - 혼합 방식(논리 요약 → 후보 검색 → LLM 판정): 2,245쌍을 판정해 598쌍이 유사
   - 결과: `schema_v03/similarity/hybrid/`
   - 뷰어: `schema_v03/similarity_neighbors.html`
7. **관계형 DB**: `schema_v03/calc1_killer.sqlite`
   - 테이블: problems, items, item_links, branches, branch_leaves, exclusions, similarity, problem_edges 뷰
   - 그래프 뷰어: `schema_v03/db_graph.html`
8. **생성 실험** (진행 중): `data/processed/killer/gen_exp/`
   - 뷰어: `gen_exp/gen_viewer.html`
   - 실험 1: 파생 대상 생성 방식 4가지(A 기본, B 전체참조, C 반복, D 발산-수렴) × 베이스 2개(2023-9월-공통-22, 2026-수능-공통-21)
   - 실험 2: 미지 대상 결정 방식 3가지(A 자유정의, B 메뉴선택, C 베이스유지)
   - 실험 3: 숨은 조건 생성 방식 4가지
   - 평가는 모두 블라인드 LLM 채점입니다. 기준: 표면 겹침, 낯섦, 생각 요구, 계열 유지, 타당성, 어울림 등

## 2. 사용자와 합의한 결정 사항

- **이 프로젝트는 모델 학습용이 아니다.** 학습 데이터라고 가정하지 않는다.
- **EBS 해설은 저작권 자료다.** 문체 참고로만 쓴다.
- **질문 방식**: 사용자는 AskUserQuestion 대화창을 싫어한다. 질문은 본문에 글로 쓴다.
- **파이프라인**: 스키마로 탈맥락화 → 관계 DB → 소재 검색·변형(검색한 소재는 반드시 한 번 더 변형) → Open Optimization(수정 에이전트 + 제약 검증 에이전트 반복)
- **DB 관계**
  - 같은 문항의 항목끼리는 모두 연결한다.
  - 다른 문항 사이는 파생 대상↔파생 대상, 숨은 조건↔숨은 조건만 연결한다.
  - **관계 구성에는 논리 유사도만 쓴다.** 표면 유사도는 쓰지 않는다.
- **생성의 새로움 검사는 표면 유사도가 메인이다.**
- **드래프트 레시피**
  - 드래프트는 문장이 아니라 상세한 스키마 인스턴스로 먼저 만든다.
  - 순서: 파생 대상 → 미지 대상 → 숨은 조건
  - 숨은 조건은 **한 번에** 생성한다. 위장 언어를 따로 입히는 2단계 방식은 기각했다.
  - 숨은 조건 생성 시 레퍼런스 조건을 최대한 다 보여 준다.
  - 숨은 조건은 base 문항과 연결 문항이 쓴 조건이 아니어야 한다.
- **참신함의 정의**: 다르기만 한 것이 아니라 **낯설어야** 한다. 처음 보는 느낌이어야 한다.
- **베이스 문항**: 미적분I 21·22번급 최고난도에서 고른다.

## 2-1. 생성 실험 결과 요약 (2026-12-10 밤, 블라인드 LLM 채점)

**실험 1: 파생 대상** (베이스당 방식별 6후보)
- 합격 기준: 계열 유지 + 타당 + 낯섦 ≥4 + DB 표면겹침 ≤2
- **C 반복(생성 → 비평·수정 3라운드)이 압도적이었다.** 합격 수: 2023-9월-22 2/6, 2026-수능-21 6/6. 낯섦은 3.8~4.3, 생각요구는 4.7.
- A(기본)와 B(전체참조)는 낯섦 2~3으로, 베이스 장치의 변형 수준에 그쳤다. D(발산-수렴)는 상세화 과정에서 기출 쪽으로 회귀하거나 타당성 탈락이 생겼다.
- 주의: C의 비평자와 최종 평가자가 같은 모델이라, C가 채점 기준에 맞춰졌을 가능성이 있다. 사람이 직접 봐야 한다.

**실험 2: 미지 대상**
- A(파생 대상의 렌즈에 맞춰 자유 정의)가 가장 좋았다. 렌즈 작동 4.3~5.0.
- C(베이스 미지 대상 유지)는 새 파생 대상과 맞지 않는 경우가 생겼다. 2026-수능-21에서 자유도 적정 2.3.
- 결론: "파생 대상 → 미지 대상" 순서를 지지한다.

**실험 3: 숨은 조건** (조합 4개 × 방식 4개 × 6후보)
- 합격 기준: 성립 + 금지 목록과 논리 겹침 없음 + 낯섦 ≥4 + DB 표면겹침 ≤2 + 어울림 ≥4
- 합격 수 합계(각 24후보 중): A 7, B 8, **C 10**, D 3
- C는 어울림(4.5~4.8)과 생각요구가 가장 높았다. 하지만 실험 1만큼 압도적이지는 않았다. 조합 0(2026-수능-21)에서는 A가 4개로 가장 많았다.
- 숨은 조건의 낯섦 평균은 3~4 수준이다. 파생 대상보다 "정말 처음 보는" 조건을 만들기가 더 어렵다.
- 결과 보기: `gen_exp/gen_viewer.html`의 "최종 조합" 탭과 "실험3" 탭

## 3. 다음 할 일

1. 생성 실험 1~3의 결과를 보고 방식별로 비교한다. 뷰어 `gen_exp/gen_viewer.html`에서 확인한다.
2. 사용자와 함께 판단한다: 어느 방식이 "베이스·연결 문항과 정말 다르고 낯선" 파생 대상과 숨은 조건을 만드는가.
3. 그다음: 분기·배제 설계 → 자유도 확정과 직접 조건 → 문장 작성 → 풀이와 최적화 루프

## 4. 실행 방법

```bash
# 의존성: python3 (표준 라이브러리만), Node(뷰어 확인용 puppeteer-core + KaTeX), claude CLI (LLM 호출)
cd tools/render && npm install && cd -

# 스키마 뷰어 / DB / 그래프
python3 tools/render/build_schema_viewer.py
python3 tools/db/build_db.py && python3 tools/render/build_db_graph.py

# 유사도 (이미 끝난 조각은 건너뜀)
python3 tools/similarity/hybrid.py summarize|retrieve|judge|check

# 생성 실험 (이미 끝난 결과는 건너뛰므로 다시 실행하면 이어서 진행됨)
python3 tools/gen/exp1_derived.py run && python3 tools/gen/exp1_derived.py eval
python3 tools/gen/exp2_unknown.py run && python3 tools/gen/exp2_unknown.py eval
python3 tools/gen/exp3_hidden.py run && python3 tools/gen/exp3_hidden.py eval
python3 tools/render/build_gen_viewer.py
```

LLM 호출은 `claude -p --model opus`(Claude Code 비대화형 모드)로 하며, 구독 사용량에서 차감됩니다.

## 5. 세션 이어 가기

`.claude-session/` 폴더에 이 대화 기록과 메모리가 있습니다. 다른 컴퓨터에서 이어 가는 방법:

```bash
# 레포를 ~/Workspace/celetial 에 클론한 뒤
mkdir -p ~/.claude/projects/-Users-hjyang-Workspace-celetial
cp .claude-session/*.jsonl ~/.claude/projects/-Users-hjyang-Workspace-celetial/
cp -r .claude-session/memory ~/.claude/projects/-Users-hjyang-Workspace-celetial/
cd ~/Workspace/celetial && claude --resume
```

- 경로(사용자 이름 `hjyang`, 폴더 `~/Workspace/celetial`)가 같아야 `--resume` 목록에 나타납니다.
- 경로가 다르면 새 세션에서 이 문서(`docs/handoff.md`)를 먼저 읽게 하면 됩니다.

## 2-2. 닫힌 최적화용 검수 체크리스트 (2026-12-11)

- 범위: 미적분I·미적분II·대수. 그림과 빈칸형은 만들지 않는다(사용자 결정).
- 문서: `docs/checklist_v1.md`, 뷰어: `data/processed/killer/checklist/checklist_v1.html`
- 하드 59(위반 1개면 불합격) / 소프트 43(상·중·하). 항목마다 점검 질문, 통과·위반 기준, 근거, 기출 준수율.
- 만든 과정: 킬러 기출 343문항에서 관행 관찰 763개 추출(`tools/checklist/mine.py`) + 시대인재 피드백 41개 유형 → v0(`checklist_v0.py`) → 기출 343문항 검증(`validate.py`) → v1(`checklist_v1.py`, 변경 이력 CHANGES) → 범위 기출 262문항 하드 재검증(`validate_v1.py`): 위반 1, 경계 13 → 경계 반영.
- 다음: 체크리스트를 판정 에이전트 프롬프트로 바꾸고, 수정 에이전트와 반복하는 닫힌 최적화 루프를 만든다.
