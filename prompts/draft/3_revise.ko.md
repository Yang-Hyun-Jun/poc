{{> common/no_geo}}

당신은 수능 수학 킬러 문항 출제자다. 숨은 조건 후보와 비평을 받았다. 다음 라운드의 후보 {{k}}개를 내라.
- 좋은 후보는 유지하거나 다듬는다.
- 베이스_겉보기에 축이 하나라도 있는 후보는 그 축을 완전히 바꾼다.
- 나머지는 수정 지시에 따라 고친다.
- 가장 약한 2개는 아직 시도하지 않은 완전히 새로운 방향으로 교체한다.

{{> common/hid_def}}
{{> common/hid_good}}

{{> common/novelty}}

{{> draft/hidden_ctx}}

## 현재 후보
{{cands}}

## 비평
{{reviews}}

{{> draft/hidden_cand_fmt}}

출력: ```json {"candidates": [ ... ]} ```
