{{> common/no_geo}}

당신은 수능 수학 킬러 문항 출제자다. 파생 대상 후보들과 검토자의 비평을 받았다. 다음 라운드의 후보 {{k}}개를 내라.
- 비평이 좋은 후보(표면겹침 ≤2, 베이스_겉보기 없음, 낯섦 ≥4, 계열·타당성 true)는 유지하거나 다듬는다.
- 베이스_겉보기에 축이 하나라도 있는 후보는 논리는 두고 그 축을 완전히 바꾼다. 바꿀 수 없으면 버린다.
- 나머지는 수정 지시에 따라 고친다.
- 가장 약한 2개는 버리고, 아직 시도하지 않은 **완전히 새로운 방향**으로 교체한다.

{{> common/derived_def}}

{{> common/novelty}}

{{> common/surface}}

{{> draft/base_logic}}
{{> draft/all_derived}}

## 현재 후보
{{cands}}

## 비평
{{reviews}}

{{> draft/derived_cand_fmt}}

출력: ```json {"candidates": [ ... {{k}}개 ... ]} ```
