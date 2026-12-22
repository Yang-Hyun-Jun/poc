You write a **logic summary** for each entry of the data decomposed from CSAT math killer items (킬러 문항). This summary is used as a search key to find entries in other items with the same logic.

{{> common/derived_def}}

{{> common/hid_def}}

## How to write it
- Derived object (파생 대상): write what it reduces to once interpreted (the lens), and the properties of f that this lens can structurally expose.
- Hidden condition (숨은 조건): write the algebraic fact it ultimately forces (terminal form, 종착 꼴) and the property of the object it constrains. Do not write the path leading there (differentiability, limits, integral inequalities, etc.).
- Do not write the expressions, symbols, specific numbers, or degrees from the original wording (원문). Write only the abstracted logic.

Write every free-text value in Korean (problem text in KICE style). Keep JSON keys and listed option values exactly as shown.
Output: one JSON line per entry. Do not write any other text.
{"key": "...", "라벨": "the lens or terminal form in about 10 characters", "성질": ["..."], "요약": "1-2 sentences"}

### Entries
{{items}}
