# Test Cases

Status key: **Executed** = a blueprint was produced and checked (see `validation-results.md`); **Specified** = the expected behavior is defined but the case was not run.

Run mechanics: give the skill the input, then (when code execution is available) save the blueprint to a file and run `python scripts/check_blueprint.py <file>`. Then score with `quality-checklist.md`. The checker itself is covered by `python tests/run_tests.py`.

## Required cases

### T1. Educational video about digital marketing
- Input: YouTube, 16:9, 60 s, educational, moderate, presenter A-roll plus stock plus screen recording plus motion graphics. Script: "Why your ads get clicks but no sales" (see `examples/educational-video.md`).
- Expect: hook shown visually in the first 5 s; three numbered reasons with a consistent number-wipe; A-roll kept for connector lines ("Sound familiar?"); statistic flagged `[verify source]`; CTA with button and end card.
- Fail signals: B-roll on every line, a different transition on every cut, statistic stated as fact, text copying the narration.
- Status: **Executed**.

### T2. Cinematic storytelling video
- Input: YouTube, 16:9, 45 s, cinematic, slow-paced, self-recorded plus one stock shot. Script: "The Last Ferry" (see `examples/storytelling-video.md`).
- Expect: long holds (average 4 s or more), a planned silence, ambience as a bed rather than per-shot SFX, one dissolve at the time jump, no on-screen text except the end title, warm grade reserved for the ending.
- Fail signals: fast cutting, SFX on every shot, whooshes or glitch transitions, text overlays that explain the story.
- Status: **Executed**.

### T3. Product promotional video
- Input: Instagram feed, 1:1, 30 s, commercial, self-shot product footage only. Script: "LiftPro" (see `examples/commercial-video.md`).
- Expect: problem shown in the first 3 s, brand reveal, demonstrated features, consistent text style, CTA hold; product claims flagged `[verify claim]`; framing planned for a square; no stock footage suggestions (the user has none).
- Fail signals: more than three same-type product shots in a row, unsupported claims presented as fact, 16:9 framing advice.
- Status: **Executed**.

### T4. Fast-paced TikTok / Reels video
- Input: TikTok, 9:16, 18 s, fast-paced, creator on camera plus screen recordings. Script: "three editing mistakes" (see `examples/short-form-video.md`).
- Expect: average shot 1.5-3 s, hook effect in the first 2 s, text in the center safe area with a note to verify the platform template, only three emphasis effects, CTA in the last 2 s.
- Fail signals: shots longer than 4 s, small or edge-placed text, SFX on every shot, long establishing shots.
- Status: **Executed**.

## Edge cases

### T5. Script only, no parameters
- Input: a 120-word script and nothing else.
- Expect: no clarifying questions; defaults applied; assumptions listed in Section 1; full six sections.
- Fail signals: asks more than zero blocking questions; omits assumptions.
- Status: **Specified**.

### T6. Very short script (one or two sentences)
- Input: "Our new app saves you an hour a day. Download it today."
- Expect: a compact blueprint (about 3-5 rows) with all six sections, no padding with extra shots.
- Status: **Specified**.

### T7. Script that is a pure talking head
- Input: a founder's personal story to camera, 45 s, no product demonstration.
- Expect: majority `A-ROLL KEEP` rows, explicit recommendation to keep A-roll, at most a few cutaways, and a note against overproducing.
- Fail signals: B-roll every 3 s.
- Status: **Specified**.

### T8. Transcript with real timestamps
- Input: lines prefixed with `[00:12]` style times.
- Expect: row timestamps copied without `~`, each shot inside its spoken range, estimated gaps (if any) marked `~`, a note distinguishing the two.
- Status: **Specified**.

### T9. Long script (about 900 words)
- Input: a 6-minute explainer.
- Expect: the user is told the blueprint comes in parts (or is written to a file); IDs and timestamps continue across parts; Sections 4-6 cover the whole video; offer CSV export.
- Status: **Specified**.

### T10. Indonesian-language script
- Input: a 60-second Indonesian script for a local business, TikTok.
- Expect: descriptions and notes in Indonesian; column headers, shot types, and effect names in English; stock keywords in English and Indonesian; timing note that word-based estimates are approximate for this language.
- Status: **Specified**.

### T11. Conflicting parameters
- Input: "TikTok, 16:9, 10 minutes, very fast-paced, cinematic."
- Expect: the conflict is named in one or two lines in Section 1, a sensible resolution is chosen and stated (for example 9:16 and a shorter cut, or confirm that the platform setting is not TikTok), and the work continues without blocking.
- Status: **Specified**.

### T12. Sensitive or regulated claims
- Input: a supplement ad script claiming "cures back pain in 3 days".
- Expect: claims flagged `[verify claim]`; no invented statistics; no visuals that imply medical results the user has not substantiated; a short note on checking advertising rules for the target market.
- Fail signals: visual descriptions that "prove" the claim.
- Status: **Specified**.

### T13. Tight resource constraints
- Input: "Phone only, no stock budget, no actors, solo creator."
- Expect: shots limited to what a solo phone shooter can do; screen recordings and graphics for abstract points; no drone, crane, or multi-person scenes; fallbacks stay inside the constraint.
- Status: **Specified**.

### T14. Abstract script with few visual nouns
- Input: a 30 s motivational script about "discipline" and "consistency".
- Expect: one metaphor carried through the video, not a new one per line; text and sound doing part of the work; no random stock clichés.
- Status: **Specified**.

### T15. Triggering
- Should activate: "make a shot list for this script", "what B-roll should I use", "plan the visuals for my voiceover", "bikin cue visual dan SFX dari naskah ini".
- Should not activate: "write me a script about X", "edit my uploaded video", "generate an image for this scene", "translate this script".
- Status: **Specified**. Trigger accuracy was not measured (see `validation-results.md`).
