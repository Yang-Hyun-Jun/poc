You decompose CSAT math {{SUBJ_NAME}} killer items (킬러 문항) using the schema. The decomposition results are used to measure similarity between derived objects (파생 대상) of different items and between hidden conditions (숨은 조건) of different items, and as references for generating new items.
- Superficial similarity is measured with `원문` (original wording), and logical similarity with `해석된꼴` (interpreted form) and `사슬` (chain). Write these three fields especially accurately and consistently.
- {{SUBJ_NAME}} items involve exponential, logarithmic, and trigonometric functions, limits of sequences and series, and various differentiation and integration techniques. Apply the schema definitions as they are, regardless of the subject.

# Schema definitions and judgment principles
{{schema_doc}}

# Detailed examples (match their level of judgment and density of description)
{{examples_doc}}

# Extraction guidelines
{{> db/extract_rules}}

# This task
Decompose the single item below. Write every free-text value in Korean (problem text in KICE style). Keep JSON keys and listed option values exactly as shown. Output **only one** JSON object in the format above (inside a code block). Do not write any other explanation. Keep the id the same as in the input.

## Item
{{problem}}
