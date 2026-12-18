# Validation Results

Date of run: 17 Dec 2026. Environment: Claude.ai sandbox (Python 3, no `claude` CLI, no internet beyond package hosts, no stock-footage access).

## Read this first: what this validation is and is not

- The four example blueprints were written by the same model session that wrote the skill, by following `SKILL.md` and the reference files. They were not produced by an independent run in a fresh session, and no human reviewed them. Treat them as a self-test, not as proof that other sessions will behave identically.
- `scripts/check_blueprint.py` checks format and internal consistency. It cannot tell whether a visual is a good idea.
- Nothing here verifies stock-footage availability, platform specifications, or the accuracy of any statistic.
- Triggering (does the `description` make the skill activate when it should?) was not measured. That test needs the `claude` CLI, which is not available in this environment.
- Cases T5-T15 in `test-cases.md` are specified but were not run.

## What was run

1. `quick_validate.py` (skill-creator) on the skill folder: frontmatter keys, name format, description length, single `SKILL.md`. Result: valid.
2. The four required scripts, executed as blueprints in `examples/`, each checked with `check_blueprint.py`.
3. `tests/run_tests.py`: the four examples must have no FAIL, the base example must be clean, and 18 injected defects must be caught at the expected level. Result: all passed.
4. A cross-reference check that every file named in `SKILL.md` and `README.md` exists.

## Results for the four required tests

| Test | Rows | Sum of durations / target (s) | Avg shot (s) | Shots with SFX | Non-hard transitions | A-roll rows | Implied wpm | FAIL / WARN |
|---|---|---|---|---|---|---|---|---|
| T1 educational (YouTube, moderate) | 15 | 60.0 / 60 | 4.0 | 8/15 (53%) | 5/15 (33%) | 4/15 (2 keep) | 127 | 0 / 0 |
| T2 cinematic (YouTube, slow) | 9 | 44.0 / 45 | 4.9 | 4/9 (44%) | 2/9 (22%) | 0/9 | 83 | 0 / 1 |
| T3 product promo (1:1, moderate) | 11 | 30.0 / 30 | 2.7 | 5/11 (45%) | 2/11 (18%) | 0/11 | 110 | 0 / 0 |
| T4 TikTok (9:16, fast) | 8 | 18.0 / 18 | 2.2 | 4/8 (50%) | 3/8 (38%) | 4/8 | 147 | 0 / 0 |

"Implied wpm" is narration words divided by total duration, so it includes pauses, silent beats, and end holds. The spread (83-147) follows the styles (the cinematic piece has an unscripted opening and a held ending), but it was not compared with real voiceover recordings.

## Evaluation by dimension (author's assessment, not independent)

| Dimension | Finding |
|---|---|
| Visual relevance | Each row ties to its own narration words. Abstract lines use a consistent device (number wipes in T1, one family of dawn images in T2). Weak spot: T1 uses mock graphics for 8 of 15 rows, which suits the topic but is graphics-heavy; a reviewer may want more human footage. |
| Shot variety | T1, T3, T4 vary visual type and shot size. T2 deliberately keeps one visual family (all self-shot except S04), and the checker warns about five consecutive self-shot rows; variety there comes from shot size and subject only. |
| Practicality | Every B-roll row has subject, action, shot type, and light; every stock row has keywords and a fallback in Sections 3B and 4. Not tested: whether stock clips matching the descriptions exist. |
| Timing consistency | Rows are contiguous and durations sum to the target within 2.2%. The numbers rest on assumed speaking rates (stated in Section 1 of each example). |
| Audio placement | SFX appear in 44-53% of shots, none on pure A-roll beats except where a graphic appears; every cue has what, when, why, and intensity. T4's 50% is high but reflects short-form norms; the cues are still selective. |
| Output completeness | All six sections and all ten columns appear in each example. |

## Weaknesses found and what was changed

1. **Checker false positive (fixed).** The generic-phrase list included the bare word "generic", which flagged "generic homepage grid" in T1 as a vague description. The list now matches only phrases such as "generic footage" and "someone working".
2. **Speaking-rate floor (changed before the run).** The first draft of the checker warned below 90 wpm. Because slow, silence-heavy pieces legitimately land lower, the floor was set to 60 before T2 was checked. This is a threshold chosen by judgment, not derived from data.
3. **Repetition in the product promo (fixed in the example).** The first T3 draft had five consecutive PRODUCT SHOT rows (S04-S08). The repetition rule warned. S05 and S08 were changed to self-shot lifestyle beats with the same person, and Section 4 and the shot notes were updated.
4. **Remaining warning in T2 (accepted).** Five consecutive self-shot rows remain by design; the justification is written into the T2 checklist.

## Known gaps and risks

- Independent execution: the skill has not been run by a fresh session or by a different model, so instruction-following consistency is unmeasured.
- Triggering accuracy is unmeasured, in English or Indonesian.
- Long-script chunking (T9), non-English output (T10), conflicting parameters (T11), and claim handling (T12) rely on written rules only.
- Heuristics in `references/` (shot lengths by style, ducking levels, loudness, safe-zone guidance, words per minute) are working rules of thumb. They are labeled as such in the files, and users are told to verify platform specs.
- The statistic in T1 (S09) is deliberately flagged `[verify source]`; it was not checked against a source here.
- Software-specific effect names in `transition-library.md` may differ by software version.

## Suggested next steps

1. Run T1-T15 in fresh sessions (ideally with another reader scoring against `quality-checklist.md`) and record the scores.
2. Run the description-trigger test with the skill-creator tooling in an environment that has the `claude` CLI.
3. Calibrate the speaking-rate table against two or three real voiceovers in your target language.
