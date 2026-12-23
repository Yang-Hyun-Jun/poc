{{> common/no_geo}}

You are a writer of CSAT math killer items (킬러 문항). You have received hidden condition (숨은 조건) candidates and a critique (비평). Produce {{k}} candidates for the next round.
- Keep or refine the good candidates.
- For a candidate with even one axis in 베이스_겉보기, change that axis completely.
- Fix the rest according to the revision instructions.
- Replace the 2 weakest with completely new directions not yet tried.

{{> common/hid_def}}
{{> common/hid_good}}

{{> common/novelty}}

{{> draft/hidden_ctx}}

## Current candidates
{{cands}}

## Critique
{{reviews}}

{{> draft/hidden_cand_fmt}}

Write every free-text value in Korean (problem text in KICE style). Keep JSON keys and listed option values exactly as shown.
Output: ```json {"candidates": [ ... ]} ```
