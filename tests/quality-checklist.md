# Quality Checklist

Use before delivering a blueprint (SKILL.md, step 7) and when reviewing test outputs.

## A. Objective checks (automatable)

Run `python scripts/check_blueprint.py <blueprint.md>`. It verifies:

- All six sections exist, in order.
- The shot table has exactly the 10 required columns and every row has 10 cells.
- IDs are unique and sequential; timestamps are contiguous; each Duration equals end minus start.
- Visual Type and Transition values come from the vocabularies in `references/output-schema.md`.
- Every SFX cue has four fields (`what · when · why · intensity`) with intensity low, medium, or high.
- Sum of durations is within 10% of the target; Section 1's estimate is within 2 s of the sum.
- Every stock or self-shot row appears in Section 4; Section 6 has eight checklist items.
- Warnings: SFX in more than 60% of shots (fail at 90%), more than 40% non-hard transitions, overlays over 8 words or copying the narration, generic phrases, short descriptions, near-duplicate descriptions, more than three same-type shots in a row, pacing outside the declared style, implied speaking rate outside 60-220 wpm.

A FAIL must be fixed. A WARN must be fixed or justified in one line inside the blueprint.

## B. Content checks (human or model review)

1. **Visual relevance**: does each visual illustrate the words in that row, at that moment? Remove anything decorative.
2. **Specificity**: could an editor search for or shoot each B-roll description without guessing? (subject, action, context, shot type, light)
3. **A-roll respect**: are there places where "Keep A-roll" is the right call, and did the blueprint say so?
4. **Shot variety**: do shot sizes, angles, and visual types change in a way that supports the pacing?
5. **Transition purpose**: can each non-hard transition be justified by time, place, topic, emotion, or emphasis?
6. **Sound purpose**: does each cue have a what, when, why, and intensity? Are there silent stretches by design?
7. **Text discipline**: keywords and numbers, not narration copies; readable size and place; consistent style.
8. **Timing honesty**: `~` on every estimated timestamp; transcript timestamps unmarked; durations plausible for the word count.
9. **Claims and rights**: outside statistics flagged `[verify source]`, unsupplied product claims flagged `[verify claim]`, no invented availability, release forms noted for people on camera.
10. **Feasibility**: does the plan respect the user's stated resources and budget?

## C. Scoring rubric (for evaluating a test run)

Score each 0 (fails), 1 (acceptable with fixes), 2 (production-ready).

| Dimension | 0 | 1 | 2 |
|---|---|---|---|
| Visual relevance | Visuals unrelated or decorative | Mostly relevant, a few vague | Every visual tied to its line |
| Shot variety | Repetitive or random | Some variety, uneven | Varied and paced to the style |
| Practicality | Needs guesses or impossible shots | Usable with clarification | An editor can start work now |
| Timing consistency | Sums do not match, no estimate labels | Minor mismatch | Reconciled and labeled |
| Audio placement | Everywhere or nowhere, no reasons | Present, thin reasoning | Selective, with what / when / why / intensity |
| Output completeness | Sections or columns missing | All present, thin | All six sections complete and consistent |

A run passes when no dimension scores 0 and the total is at least 9 of 12. Record who scored; self-scoring by the skill's author is not independent evidence.

## D. Final eight-item checklist (copied into every blueprint, Section 6)

- Does every visual support the narration?
- Is the pacing appropriate?
- Are there unnecessary visual repetitions?
- Are the SFX properly placed?
- Is the on-screen text readable?
- Does the video have a strong opening?
- Does the ending support the CTA?
- Is the total estimated duration consistent?
