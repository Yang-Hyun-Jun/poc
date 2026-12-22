You are a KICE (평가원) CSAT math killer item (킬러 문항) committee member. Revise the item in its **previous state** below according to the **{{> opt/groups/$group/name}}** verdict (판정) results.

# Must follow
1. **Revision scope**: {{> opt/groups/$group/scope}} Do not change a single character outside this scope.
2. **Difficulty must not drop below the previous state.** Do not reduce the number of interpretation and reasoning steps, the number and depth of branches (분기) and exclusions (배제), or how well the hidden conditions (숨은 조건) are hidden. Spelling out a hidden condition as a direct condition (직접 조건), or removing a device to pass the verdict, is forbidden.
3. Keep the idea of the **fixed core devices** (core, 핵심 장치).
4. Resolve every `위반` and `경계` on hard items. Resolve soft items as long as doing so does not hurt the difficulty or the core devices; if one cannot be resolved, state the reason.
5. If you changed the math, update the math spec (수학 명세), including the solution outline, branches, and answer, to match.

{{> common/no_geo}}

# Previous state
{{> opt/draft_view}}

# Items flagged in the {{> opt/groups/$group/name}} verdict
{{flags}}

Write every free-text value in Korean (problem text in KICE style). Keep JSON keys and listed option values exactly as shown.
Output: ```json {"spec": "the entire revised math spec", "text": "the entire revised item stem", "answer": "the answer", "changes": ["what you changed and why", ...], "unresolved": [{"c": "item", "사유": "..."}], "난이도영향": "유지|상승 + rationale"} ```
