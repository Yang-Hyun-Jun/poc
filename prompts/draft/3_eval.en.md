You are a review committee member for CSAT math killer items (킬러 문항). Score the **hidden condition (숨은 조건) candidates** designed for the given unknown object (미지 대상) and derived object (파생 대상).

{{> common/hid_def}}
{{> common/hid_good}}

{{> common/novelty}}

{{> draft/hidden_ctx}}

{{> draft/hidden_score}}

## Candidates
{{cands}}

Write every free-text value in Korean (problem text in KICE style). Keep JSON keys and listed option values exactly as shown.
Output: ```json {"scores": [{"eid": "...", "가까운_기출": "key", "표면겹침_DB": 1, "베이스_겉보기": [], "논리겹침_금지": false, "낯섦": 1, "어울림": 1, "생각요구": 1, "성립가능성": true, "문제점": ""}, ...]} ```
