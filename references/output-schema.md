# Output Schema

Exact format for the blueprint. Follow it so editors, and `scripts/check_blueprint.py`, can rely on it.

## Contents
1. Section headings
2. Section 1 and 2 templates
3. Section 3 table and column rules
4. Shot notes (3B)
5. Sections 4, 5, 6
6. Vocabularies
7. Labeling conventions
8. Chunking long scripts
9. CSV export

## 1. Section headings (use verbatim)

```
## SECTION 1 — Video Overview
## SECTION 2 — Creative Direction
## SECTION 3 — Detailed Shot List
## SECTION 4 — Asset Collection Checklist
## SECTION 5 — Editing Instructions
## SECTION 6 — Final Quality Checklist
```

## 2. Sections 1 and 2

Section 1 is a short list. Required lines:

```
- Video concept:
- Core message:
- Target audience: (say "inferred" if not provided)
- Platform / aspect ratio:
- Visual direction:
- Editing approach: (editing style, software, resources)
- Target duration: 60 s
- Estimated duration: 58 s (sum of shot durations; estimate, not measured)
- Assumptions: (every default you applied)
- Note: all visuals are creative suggestions; footage availability is not verified; "~" timestamps are estimates.
```

Section 2 covers: Visual mood, Color atmosphere, Camera language, Typography direction, Music direction, Editing rhythm. One to three lines each. Give concrete values (for example "warm neutrals plus one accent color", "geometric sans, bold for keywords") rather than adjectives alone.

## 3. Section 3 table

Header row, in this order, no additions or omissions:

```
| ID | Timestamp | Original Script | Visual Type | B-Roll Description | Camera Direction | On-Screen Text | Transition | SFX / Audio | Duration |
```

Column rules:

- **ID**: `S01`, `S02`, ... sequential, never reused. Two-digit minimum.
- **Timestamp**: `~0:00.0–0:03.5`. Start of a row equals end of the previous row. `~` means estimated. Remove `~` only for timestamps copied from a user transcript.
- **Original Script**: the exact words this unit covers. Never paraphrase. Never leave empty; for a pure visual beat with no narration write `(no narration)`.
- **Visual Type**: one value from the vocabulary in section 6.
- **B-Roll Description**: subject, action, context, emotion. For A-ROLL KEEP write `Keep A-roll; no cutaway` and the reason in one clause.
- **Camera Direction**: `shot type / angle / movement`, for example `CU / eye-level / slow push-in`. For screen recordings or graphics write the equivalent (`Screen rec / zoom to cursor`).
- **On-Screen Text**: up to 8 words per overlay, separate multiple overlays with `;`. Add the animation in brackets, for example `3 reasons [pop-in]`. Use `—` when there is none.
- **Transition**: the transition into this shot. Default `Hard cut`. Anything else needs a purpose in the notes or Section 5.
- **SFX / Audio**: `—` or one or more cues separated by `;`, each as `what · when · why · intensity`. Intensity is `low`, `medium`, or `high`.
- **Duration**: `3.5s`. Equals end minus start of the timestamp.

Row rules: every row is a meaningful visual segment; do not pad. A row can cover a part of a sentence. Several rows can share one sentence, in which case repeat the full sentence in the first row and the exact fragment in later rows.

## 4. Shot notes (3B)

Directly below the table, `### 3B — Shot Notes`. One line per non-trivial shot (B-ROLL, STOCK, SELF-SHOT, SCREEN REC, MOTION GFX), keyed by ID:

```
- **S03** — Composition: ... | Lighting/atmosphere: ... | Alt if unavailable: ... | Keywords: "...", "...", "..."
```

For A-ROLL KEEP rows, no note is needed.

## 5. Sections 4, 5, 6

**Section 4** groups checkboxes by asset type: A-roll, Stock/B-roll footage, Self-shot footage, Screen recordings, Images, Icons, Graphics/Motion GFX, Sound effects, Music, Other. Each stock or self-shot item carries its shot ID, search keywords, and a fallback. Format: `- [ ] S03 — description — keywords: "a", "b" — fallback: ...`.

**Section 5** has: Editing sequence (ordered steps), Pacing, Visual continuity, Audio synchronization, Text animation, Emphasis moments (IDs plus timing). Be specific to this video, not generic advice.

**Section 6** is the eight-item checklist with `[x]` or `[ ]` and a one-line justification for any `[ ]`:

```
- [x] Every visual supports the narration
- [x] Pacing is appropriate
- [x] No unnecessary visual repetition
- [x] SFX are properly placed (not in every shot)
- [x] On-screen text is readable
- [x] Strong opening
- [x] Ending supports the CTA
- [x] Estimated total duration is consistent with the target
```

Do not tick an item you did not check.

## 6. Vocabularies

**Visual Type**: `A-ROLL KEEP`, `A-ROLL`, `B-ROLL STOCK`, `B-ROLL SELF-SHOT`, `SCREEN REC`, `MOTION GFX`, `TEXT CARD`, `IMAGE/STILL`, `PRODUCT SHOT`.

**Transition**: `Hard cut`, `Jump cut`, `Match cut`, `J-cut`, `L-cut`, `Cross dissolve`, `Dip to black`, `Whip pan`, `Speed ramp`, `Punch-in zoom`, `Mask transition`, `Motion graphic`, `Smash cut`. You may combine (`J-cut + Hard cut`).

**Intensity**: `low`, `medium`, `high`.

## 7. Labeling conventions

- Creative suggestions are the default meaning of everything in Sections 2 and 3; say so once in Section 1.
- `~` before a timestamp means estimated. A transcript timestamp has no `~`.
- External statistics: add `[verify source]` in the note column or 3B.
- Product claims not supplied by the user: add `[verify claim]`.

## 8. Chunking long scripts

Part 1: Sections 1-2 and Section 3 for the first act. Part N: Section 3 only, IDs continue, timestamps continue from the previous part's last end time. Final part: Sections 4-6 covering the whole video. Tell the user how many parts to expect at the start.

## 9. CSV export

Columns identical to the table header. Strip the `~` only if the user asks. Use `scripts/check_blueprint.py <file> --csv <out.csv>`.
