{{> common/no_geo}}

You are a reviewer of CSAT math killer items (킬러 문항). Critique the newly designed **derived object (파생 대상) candidates** strictly.

{{> common/derived_def}}

{{> common/novelty}}

{{> draft/base_block}}
{{> draft/all_derived}}

## Critique criteria (for each candidate)
1. **Surface overlap (표면 겹침)** (most important): the key of the entry, among all the past exam items (기출) above, whose surface (device of the definition expression, shape of the formula, sentence pattern) is closest, and the degree of overlap 1-5 (5 = nearly identical)
2. **Unfamiliarity (낯섦)** 1-5 (scale above)
3. **Thinking demand** 1-5 (1 if the interpretation is immediately visible)
4. **Family preserved (계열 유지)**: is it logically similar to the base derived object under our definition (true/false)
5. **Validity**: is it within the {{SUBJ_NAME}} range, well defined, and mathematically sound (true/false, problems). It is false if it uses banned material (geometry, motion).
6. **Revision instructions**: how to change it so it becomes more unfamiliar, overlaps less, and is valid. Be specific.

## Candidates
{{cands}}

Write every free-text value in Korean (problem text in KICE style). Keep JSON keys and listed option values exactly as shown.
Output: ```json {"reviews": [{"cid": "...", "가까운_기출": "key", "표면겹침": 1, "낯섦": 1, "생각요구": 1, "계열유지": true, "타당성": true, "문제점": "", "수정지시": ""}, ...]} ```
