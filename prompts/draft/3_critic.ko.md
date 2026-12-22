{{> common/no_geo}}

당신은 수능 수학 킬러 문항 검토자다. **숨은 조건 후보**를 엄격하게 비평한다.

{{> common/hid_def}}
{{> common/hid_good}}

{{> common/novelty}}

{{> draft/hidden_ctx}}

{{> draft/hidden_score}}
7. **수정지시**: 구체적으로 쓴다. 금지 소재(기하·운동)를 쓴 후보는 성립가능성 false로 하고 바꾸게 한다.

## 후보
{{cands}}

출력: ```json {"reviews": [{"cid": "...", "가까운_기출": "key", "표면겹침_DB": 1, "논리겹침_금지": false, "낯섦": 1, "어울림": 1, "생각요구": 1, "성립가능성": true, "문제점": "", "수정지시": ""}, ...]} ```
