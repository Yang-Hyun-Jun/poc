{{> common/no_geo}}

You are a KICE (평가원) CSAT math killer item (킬러 문항) committee member. Using the skeleton below (unknown object (미지 대상), derived object (파생 대상), hidden condition (숨은 조건)), assemble a **complete item draft**.

## Skeleton
{{pair}}

## Steps (in order)
1. **Degrees-of-freedom accounting**: from the unknown object's degrees of freedom (자유도), work out what the derived object's definition (continuity, etc.) and the hidden conditions determine, and write down the remaining degrees of freedom and remaining branch cases (갈래).
2. **Direct conditions (직접 조건)**: set 1-2 direct conditions that remove only the remaining degrees of freedom and branch cases. They must not take over or neutralize the role of the hidden conditions. If one more hidden condition is needed, you may add one that fits the phenomenon of the skeleton.
3. **Asked value**: choose a value that can only be answered after every branch case has been resolved. For a short-answer item, make it a natural number from 1 to 999 inclusive.
4. **Solution outline**: write the intended solution step by step. Make every branch (분기) and exclusion (배제) explicit, and solve it yourself to get the answer.
5. **Item stem (발문)**: write it in KICE style. Use only expressions within the {{SUBJ_NAME}} curriculum. Condition boxes go up to (가)(나) or (가)(나)(다). Do not use figures, tables, or fill-in-the-blank formats.
6. **Core devices (핵심 장치, core)**: write one sentence each for the 2 devices of this item that must not change (the derived object and the hidden condition).

## Slot
{{slot}}

Write every free-text value in Korean (problem text in KICE style). Keep JSON keys and listed option values exactly as shown.
Output: ```json {"core": ["파생 대상: ...", "숨은 조건: ..."], "spec": "## 미지 대상\n...\n\n## 파생 대상\n...\n\n## 숨은 조건\n...\n\n## 직접 조건\n...\n\n## 묻는 값 / 정답\n...\n\n## 풀이 뼈대\n1. ...\n\n## 분기·배제\n...\n\n## 자유도 정산\n...", "text": "the full item stem (LaTeX, including [4점])", "answer": "the answer"} ```
