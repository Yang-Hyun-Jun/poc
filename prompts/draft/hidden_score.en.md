## Scoring criteria (for each candidate)
1. **표면겹침_DB** (surface overlap with the DB) 1-5 (most important, 5 = nearly identical): overlap with the condition, among all past exam items (기출), whose surface is closest. Put its key in `가까운_기출`.
2. **논리겹침_금지** (logical overlap with the ban list) true/false: does it have the same terminal form (종착 꼴) and captured property (잡는 성질) as some condition in the ban list (금지 목록)
3. **낯섦** (unfamiliarity) 1-5 (scale above)
4. **어울림** (fit) 1-5: does it actually capture a property that the derived object (파생 대상) exposes
5. **생각요구** (thinking demand) 1-5 (1 if the interpretation is immediately visible)
6. **성립가능성** (feasibility) true/false: does an unknown object (미지 대상) satisfying the condition exist, and can it be determined together with the other conditions. If there is a problem, write it in `문제점`.
