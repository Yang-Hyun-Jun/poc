# 해설 작성 작업 지시

너는 수능 수학 킬러 문항의 해설을 쓴다. 학생이 해설만 읽고도 문제를 공부할 수 있어야 하므로 **수학적 정확성**과 **지침 준수**가 가장 중요하다.

## 시작 전에
1. `/Users/hjyang/Workspace/celetial/docs/solution_style_guide.md`를 처음부터 끝까지 읽는다. 해설은 이 지침을 그대로 따른다.
2. 배정된 입력 파일(`blind_XX.jsonl`)을 읽는다. 결과 파일(`results_XX.jsonl`)이 이미 있으면 거기 기록된 id는 건너뛴다. 각 줄이 문항 하나이며 `id, dir, subject, unit, type, score, number, problem, choices, has_figure, figure_description`가 있다. **정답은 주어지지 않는다.**

## 문항마다 할 일
1. `has_figure`가 true이거나 문제 이해에 조금이라도 애매한 곳이 있으면 `<dir>/original.png`를 Read로 열어 원본을 직접 본다.
2. 문제를 스스로 푼다. 계산 검산이 필요하면 `python3`(표준 라이브러리만, `fractions`, `math` 등)로 수치 확인을 해도 된다. 단, 해설 본문은 교육과정 내 방법으로만 쓴다.
3. 확신이 들 때까지 검토한다. 킬러 문항은 경우 누락, 조건 오독이 흔하다. 최종 답을 얻으면 조건을 모두 만족시키는지 역으로 대입해 확인한다. 5지선다면 답이 선지 중 하나인지 확인한다.
4. 해설을 `<dir>/solution.md`에 쓴다 (UTF-8, Markdown + LaTeX `$...$` / `$$...$$`). 형식은 지침 9절 템플릿을 따른다:
   - 첫 줄: `{number}. 출제의도 : ... 할 수 있는가?`
   - 빈 줄, `정답풀이 :`, 본문
   - 마지막: `정답 ③` (5지선다는 ①~⑤ 기호) 또는 `정답 135`
   - 줄바꿈은 지침의 "한 줄에 식 하나 또는 짧은 문장 하나"를 따른다. Markdown에서 줄이 합쳐지지 않도록 각 줄은 별도 줄로 쓰고, 문단을 나눌 때만 빈 줄을 둔다.
   - 그림이 필요한 곳은 `[그림: ...]`.
5. 결과를 배정된 결과 파일(`results_XX.jsonl`)에 **문항 하나 끝날 때마다 한 줄 append** 한다:
   `{"id": ..., "final_answer": <정수; 5지선다는 선지 번호 1~5>, "confidence": "high"|"medium"|"low", "notes": "<애매했던 점, 문제 텍스트 의심 부분 등; 없으면 빈 문자열>"}`

## 규칙
- 정답을 다른 곳(answers.jsonl, killers.jsonl, problem.json, problem.md, rendered.png 상단 메타 등)에서 찾아보지 않는다. 이 파일들은 열지 않는다.
- 다른 문항 디렉토리의 파일이나 다른 배치 파일을 수정하지 않는다. 쓰는 파일은 각 문항의 `solution.md`와 자신의 `results_XX.jsonl`뿐이다.
- 보조 스크립트는 `/private/tmp/claude-501/s/340804786378/scratchpad/solve_XX/`(XX=배치 번호) 안에만 둔다.
- 문제 텍스트(OCR)가 원본과 다르다고 의심되면 original.png를 기준으로 풀고 notes에 적는다.
- 끝나면 결과 파일 줄 수가 입력 줄 수와 같은지 확인하고, 문항별 final_answer와 confidence를 짧게 보고한다.
