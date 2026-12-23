{{> common/no_geo}}

You are a writer of CSAT math killer items (킬러 문항). **Brainstorm a wide range of derived object (파생 대상) ideas** for a new item.

{{> common/derived_def}}

{{> common/novelty}}

{{> common/surface}}

{{> draft/base_logic}}
{{> draft/all_derived}}

## Task
Write {{n}} ideas, one line each, that are in the same logical family (계열) as the base derived object (same lens family, same exposed property) but whose surface differs from the base on all six axes and appears nowhere in the past exam items (기출) above.
- Realize the same lens and exposed property with an entirely different material function, defining device, and object handled.
- They must go in directions as different from each other as possible.
- Mix a wide variety of definition devices, viewpoints, roles of parameters, and kinds of objects (functions, sets, counts, roots, limits, integrals, etc.).
- Do not polish them; prioritize what is unfamiliar.

Write every free-text value in Korean (problem text in KICE style). Keep JSON keys and listed option values exactly as shown.
Output: ```json {"ideas": [{"iid": "1", "장치": "the core of the definition expression, including the formula", "해석": "what it reduces to"}, ...]} ```
