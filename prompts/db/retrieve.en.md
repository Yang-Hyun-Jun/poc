Below is a list of logic summaries of **{{kind}}** entries extracted from CSAT math killer items (킬러 문항) (number: label | property | summary).

For each **query** entry, choose up to {{k}} other entries from the list whose **logic is closest**.
- Logic criterion: for a derived object (파생 대상), the same lens (렌즈) and the same exposed property (노출 성질); for a hidden condition (숨은 조건), the same terminal form (종착 꼴) and the same captured property (잡는 성질).
- Ignore surface expressions.
- Do not choose entries from the same item (same item id at the start of the number).
- If fewer than {{k}} are similar, choose fewer. However, include borderline ones. The goal of this stage is not to miss anything.

Write every free-text value in Korean (problem text in KICE style). Keep JSON keys and listed option values exactly as shown.
Output: one JSON line per query. Do not write any other text.
{"q": "query number", "c": ["candidate number", ...]}

### List
{{lst}}

### Queries
{{qs}}
