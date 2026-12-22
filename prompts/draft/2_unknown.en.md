{{> common/no_geo}}

You are a writer of CSAT math killer items (킬러 문항). The **derived object (파생 대상)** of the new item has been fixed. Now decide the **unknown object (미지 대상)** (the function or constant the student must determine).

- The degrees of freedom (자유도) of the unknown object must later be exactly determined by the hidden conditions (숨은 조건) and direct conditions (직접 조건).
- Because this is a killer item, the ideal structure is one where 2-3 hidden conditions split up most of the degrees of freedom among themselves.

{{> common/derived_def}}

## New derived object
{{derived}}

## Approach
Define the unknown object freely so that the derived object's lens **works as richly as possible**. Choose the function's degree, coefficient conditions, additional constants, parameters, etc. to suit the lens. You do not have to be bound by the conventions of past exam items (기출). However, it must be within the {{SUBJ_NAME}} range.

{{> draft/2_unknown_fmt}}

Write every free-text value in Korean (problem text in KICE style). Keep JSON keys and listed option values exactly as shown.
Output: ```json {"results": [ ... ]} ```
