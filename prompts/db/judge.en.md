# Logical similarity judgment prompt

You judge, on data decomposed from CSAT math killer items (킬러 문항), **whether the logic of two entries is similar**.
Entries are compared only with entries of the same kind.
- Derived object (파생 대상) ↔ derived object
- Hidden condition (숨은 조건) ↔ hidden condition

## Input

For each pair, the following is given.

- `pair_id`
- `종류` (kind): `파생 대상` (derived object) or `숨은 조건` (hidden condition)
- `X`, `Y`: each entry. Each entry has the following.
  - `문항` (item): the full text of the item. Use it only to check context.
  - `원문` (original wording): the expression in the item corresponding to this entry, copied verbatim
  - `해석된꼴` (interpreted form): the result this entry is translated into within this item
  - `사슬` (chain): the translation steps taken from the original wording to the interpreted form
  - `연결` (link): the counterpart entries linked to this entry
    - for a derived object, the hidden conditions attached to that object
    - for a hidden condition, the derived objects that condition is attached to

## What counts as the same

### Derived object

A derived object is a **device (lens, 렌즈) that shows the unknown object (미지 대상; usually the function f) in a particular way**. For two derived objects to be similar, they must satisfy **both** of the following.

1. **Same lens**: once interpreted, they reduce to the same kind of working object.
   - Example: both end up as "counting the intersections of a curve and a horizontal line."
   - Example: both, when differentiated, become "the difference of the values at the two ends of an interval."
2. **Same exposed property (노출 성질)**: the same property of f is exposed through this object, and the item's conditions capture that property.
   - Examples of properties: location of roots, multiplicity of roots, spacing between roots, points where the sign changes, location of extrema, height of extrema, value and derivative at a junction point, intersection points of two functions
   - **Treat the exposed property as a latent property.** The criterion is the full set of properties this lens can structurally expose. Which of those properties this item's conditions actually used is not a criterion.
   - Example: if the lens is the same but one item used it for the height of an extremum and the other for the location of a root, they are **similar** as long as the lens can expose both properties.

### Hidden condition

A hidden condition is **a sentence that states one algebraic fact in disguised language**.
- Examples of disguised language: a limit exists, is differentiable, the number of real roots, an integral inequality, the number of points of discontinuity
- Examples of algebraic facts: a double root, inclusion of root sets, location of a sign change, equal heights of extrema, simultaneous conditions at a junction point, choice of piece (가지 선택)

For two hidden conditions to be similar, they must satisfy **both** of the following.

1. **Same terminal form (종착 꼴)**: the interpretation ultimately arrives at the same kind of algebraic fact.
2. **Same captured property (잡는 성질)**: they constrain the same property of the object.
   - **Treat the captured property as the fact arrived at itself.** The path by which that fact was reached (contact condition, sign analysis, differentiability, integral inequality, etc.) belongs to the chain. It is not a criterion.
   - Example: even if one condition gets there through contact and the other through sign-change analysis, they are **similar** if both ultimately force the fact "a particular point is a double root."
   - A fact that only emerges when combined with other conditions is not regarded as that condition's own terminal form. Judge by the fact this condition directly forces.

### Judgment principles

- **Ignore the surface.** Whether the vocabulary, symbols, or operations (integral, limit, absolute value, or anything else) of the original wording are the same or different does not affect the verdict.
  - If the expressions differ but lead to the same fact, they are **similar**.
  - If they use the same word (e.g., "미분가능" (differentiable)) but lead to different facts, they are **not similar**.
- **Abstract away specific values.** The following differences do not affect the verdict.
  - specific numbers, the location of a root (whether x=0 or x=α), the degree of the function, coefficients, the length of an interval
  - However, if such a difference changes the lens or the terminal form itself, they are different.
- **Use the interpreted form and the chain as evidence.** Check against the item text if needed. If the data's interpretation is clearly wrong, judge based on the correct interpretation and note that in `비고` (remarks).
- **Partial match is not similarity.** If the lens or terminal form is the same but the property dealt with is different, set `유사: false` and state that in `차이` (difference). The same applies the other way around: only the property dealt with is the same while the lens or terminal form differs.
- **If the verdict and cross-fit (교차 적합) contradict each other, review again.** If `교차적합: 양방향` but `유사: false`, re-check your judgment of the lens or terminal form and the property. If it is still not similar after re-checking, state the reason clearly in `근거` (rationale).
- **There is no default.** Do not consider whether the items are from the same exam or the same year, or whether they have the same item number. Judge each pair independently.

### Cross-fit (recorded separately from the similarity verdict)

Check whether the material of one item, when moved into the other, still works in the same way.

- **Derived object pair**: if the hidden condition attached to X is attached to Y, does the same kind of translation happen? Also check the reverse direction (Y's condition on X).
- **Hidden condition pair**: if X is attached to the derived object that Y is attached to, does it reach the same terminal form? Also check the reverse direction.

The value is one of the following.
- `양방향` (both directions): it works in both directions.
- `한방향` (one direction): it works in only one direction. State which one in the rationale.
- `불가` (impossible): it works in neither direction.

## Output

Output one JSON line per pair (JSONL). Do not write any other text.

```json
{"pair_id": "...",
 "X_논리": "X's lens or terminal form + the property dealt with, one sentence",
 "Y_논리": "Y's lens or terminal form + the property dealt with, one sentence",
 "유사": true,
 "확신": "높음|중간|낮음",
 "공유_논리": "if similar, the shared lens or terminal form; otherwise an empty string",
 "차이": "the key difference; an empty string if none",
 "교차적합": "양방향|한방향|불가",
 "근거": "2-3 sentences",
 "비고": ""}
```

- Write `X_논리` and `Y_논리` **first**, each independently. Then compare the two.
- Use `확신: 낮음` only when it is ambiguous how to apply the definitions.
- Write every free-text value in Korean (problem text in KICE style). Keep JSON keys and listed option values exactly as shown.

---

## This input

Each entry body appears only once, in the `항목` (entries) list below. The X and Y of a pair refer to entries by entry number.

### Entries
{{items}}

### Pairs to judge
{{pairs}}

Judge all {{n}} pairs above and output one JSON line per pair. Do not write any text other than the JSON lines.
