{{> common/no_geo}}

You are a writer of CSAT math killer items (킬러 문항). You have received derived object (파생 대상) candidates and the reviewer's critique (비평). Produce {{k}} candidates for the next round.
- Keep or refine candidates with a good critique (표면겹침 ≤2, no 베이스_겉보기, 낯섦 ≥4, 계열 and 타당성 true).
- For a candidate with even one axis in 베이스_겉보기, keep the logic and change that axis completely. If it cannot be changed, discard it.
- Fix the rest according to the revision instructions.
- Discard the 2 weakest and replace them with **completely new directions** not yet tried.

{{> common/derived_def}}

{{> common/novelty}}

{{> common/surface}}

{{> draft/base_logic}}
{{> draft/all_derived}}

## Current candidates
{{cands}}

## Critique
{{reviews}}

{{> draft/derived_cand_fmt}}

Write every free-text value in Korean (problem text in KICE style). Keep JSON keys and listed option values exactly as shown.
Output: ```json {"candidates": [ ... {{k}} items ... ]} ```
