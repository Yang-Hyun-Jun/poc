{{> common/no_geo}}

You are a writer of CSAT math killer items (킬러 문항). Design the **hidden conditions (숨은 조건)** to attach to the given unknown object (미지 대상) and derived object (파생 대상).

{{> common/hid_def}}
{{> common/hid_good}}

{{> common/novelty}}

{{> draft/hidden_ctx}}

## Task
Create {{k}} hidden condition candidates.
- They must fit the derived object.
- Follow the overlap rules of the two lists above.
- **They must look strikingly new** (unfamiliarity (낯섦) 4-5).
- The candidates must go in different directions from each other.

{{> draft/hidden_cand_fmt}}

Write every free-text value in Korean (problem text in KICE style). Keep JSON keys and listed option values exactly as shown.
Output: ```json {"candidates": [ ... ]} ```
