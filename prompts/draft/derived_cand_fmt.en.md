Format of one candidate (a schema instance):
{"cid": "candidate number",
 "원문": "the definition expression exactly as it will appear in the item (LaTeX, $...$). Define it using the unknown object f, etc.",
 "해석된꼴": "what this derived object becomes once interpreted (formula)",
 "사슬": ["first expression of the original wording", "next translation", "...", "interpreted form"],
 "렌즈": "the working object it reduces to once interpreted, one line",
 "노출성질": ["properties of f that this lens exposes"],
 "요구_미지대상": "the form of unknown object needed for this derived object to work (e.g., 최고차항 계수 1인 삼차함수 f, 실수 t)",
 "생각_요구_지점": "where the student has to think",
 "낯선_지점": "what gives the feeling of never having seen it before",
 "가까운_기출": "key of the closest past exam entry and how this differs from it"}
