## Output format

```json
{
  "id": "2023-수능-공통-22",
  "unknowns": [
    {"id": "U1", "원문": "최고차항의 계수가 1인 삼차함수 $f(x)$", "종류": "함수|수열|상수", "주어진정보": "삼차, 최고차항 계수 1", "자유도": 3, "해석된꼴": "$f(x)=x^3+px^2+qx+r$", "출처": null}
  ],
  "givens": [
    {"id": "M1", "원문": "...", "해석된꼴": "..."}
  ],
  "derived": [
    {"id": "D1", "원문": "...", "해석된꼴": "...", "사슬": ["a statement briefly summarizing the original wording", "intermediate form", "interpreted form"], "재료": ["U1"]}
  ],
  "hidden_conditions": [
    {"id": "H1", "조건번호": "(가)", "원문": "...", "해석된꼴": "...", "사슬": ["...", "...", "..."], "대상": ["D1"], "겨냥": "이산|연속|둘다|범위만"}
  ],
  "direct_conditions": [
    {"id": "C1", "조건번호": "(나)", "원문": "...", "해석된꼴": "...", "대상": ["U1"], "겨냥": "이산|연속|둘다|범위만", "비고": null}
  ],
  "branches": [
    {"id": "B1", "상위갈래": null, "여는계기": "...", "여는근거": ["H1"], "나누는기준": "...",
     "갈래": [{"id": "B1a", "내용": "..."}, {"id": "B1b", "내용": "..."}],
     "출처": "개형|부호|대소|정수성|점화"}
  ],
  "exclusions": [
    {"대상갈래": "B1a", "사용조건": ["H2"], "근거": "조건 위반|내부 모순|범위·정수성|충분조건 실패", "배제논리": "..."}
  ],
  "남은갈래": ["B1b"],
  "충분조건확인": "... or null",
  "이산끝": "확정|갈래 수집|원소 수집|불필요|없음",
  "단서": [{"내용": "...", "근거": "what situation became settled so that this clue became usable"}],
  "연속끝": "결정|범위|소거|불필요",
  "비명시상수": [],
  "잔여무관자유도": [],
  "출력": "값|집계|경계|판정",
  "출력내용": "the value to find and the one-line final computation leading to the answer",
  "총번역수": 5,
  "유형": "4단계형|4단계형(단서 없음)|갈래 수집형|원소 수집형|범위→최적화형|소거형|보기 판정형|정의 위장형|직접 계산형|빈칸형",
  "비고": "points where the judgment was ambiguous, points hard to capture in the schema (null if none)"
}
```

## Rules for writing it as JSON
The definitions of the fields and the judgment criteria follow the schema definition above. Below are only the things to observe when writing it as JSON.

### 원문 (original wording) and 해석된꼴 (interpreted form)
- **Cut** only the relevant part from the problem field **verbatim** (including LaTeX; do not summarize or rewrite). For a condition split by P3, cut only that part of the original wording as well.
- If the interpreted form needs no change, write the same string as the original wording. Write **the interpretation used in this item's reference solution**.

### 사슬 (chain)
- Write it as a **list** instead of the arrow notation in the schema. The first element is a statement briefly summarizing the core of the original wording; the last element is the interpreted form. The number of steps is `len - 1`.
- If no change is needed, leave it as `[]`. If the chain is empty, it is not a hidden condition (it is a direct condition).
- Write each element so that the **mathematical statement** shows, rather than the item's specific numbers.
  - Example: "$f(x)=t$의 실근 개수" → "수평선 $y=t$와 $y=f(x)$의 교점 개수" → "t가 극값의 높이를 지날 때 개수가 바뀜" (number of real roots of $f(x)=t$ → number of intersections of the horizontal line $y=t$ and $y=f(x)$ → the count changes when t passes the height of an extremum)

### Branches (분기) and exclusions (배제)
- If a branch case (갈래) splits again, write the parent branch case id in `상위갈래`.
- If you did not make a branch because it is interval-by-interval computation (a computational split), leave a brief note of that judgment in `비고`.
- Do not turn parts where the reference solution reasons directly without branching into branches.

### Items with statements (ㄱ, ㄴ, ㄷ)
- Set the output to `판정` and the type to `보기 판정형`.
- If a statement needs interpretation like a hidden condition, put it in hidden_conditions. Set `조건번호` to "ㄱ", "ㄴ", "ㄷ" and leave `겨냥` as "불필요".
- Do not turn the process of finding a counterexample for a statement into a branch. Summarize it in `비고`.

### Other
- Do not make up anything that is not in the reference solution.
