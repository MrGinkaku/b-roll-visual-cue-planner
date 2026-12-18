# Transition Library

Default to a hard cut. Use anything else only when it serves the story.

## Contents
1. The transition test
2. Library
3. Budget
4. Software notes
5. Anti-patterns

## 1. The transition test

A transition is justified when it does at least one of these:
- marks a change of **time** or **place**;
- marks a change of **topic** or **emotion**;
- adds **emphasis** to a specific word or beat;
- hides a **jump** (a cut in the middle of a take) or a continuity problem;
- creates **rhythm** that matches the music or narration.

If none applies, use a hard cut.

## 2. Library

| Transition | What it is | Use when | Avoid when | Typical length |
|---|---|---|---|---|
| Hard cut | Instant switch | Default; follows speech rhythm | Never wrong, but overused cuts on a single static angle get dull | 0 |
| Jump cut | Cut within one angle, skipping time | Tighten talking-head pace, show energy | Over a serious or slow emotional moment | 0 |
| Match cut | Cut on matching shape, motion, or subject | Linking two ideas visually ("from seed to tree") | You cannot find two shots that truly match | 0 |
| J-cut | Next shot's audio begins before its picture | Smooth entry into a new topic; the voice leads | Fast-paced content with no breathing space | audio 0.3-1 s early |
| L-cut | Previous shot's audio continues over the next picture | Keep the narration flowing while the picture changes | Same as above | audio 0.3-1 s late |
| Cross dissolve | Gradual blend | Passage of time, gentle mood, memory | Energetic or urgent content | 0.5-1.5 s |
| Dip to black / white | Fade out then in | Chapter break, ending, big emotional shift | Routine topic changes | 0.5-1.5 s |
| Whip pan | Fast pan blurring into the next shot | Energy and location change; works with a whoosh | Calm or serious tone | 0.2-0.5 s |
| Speed ramp | Speed changes within a clip | Dramatic emphasis, sports or action beats | Talking-head content | 0.5-1.5 s |
| Punch-in zoom | Quick scale-up on the same shot | Emphasize a word, a claim, a reaction | Overused; more than every 8-10 s feels frantic | 0.2-0.6 s |
| Mask transition | Shape or object reveals the next shot | Creative reveal tied to an on-screen object | Without a physical anchor in the shot | 0.3-0.8 s |
| Motion graphic | Animated shape, title, or wipe | Section changes in explainers and commercials | Minimalist or documentary tone | 0.5-1.2 s |
| Smash cut | Abrupt cut from quiet to loud or the reverse | Shock, humor, contrast | When there is no contrast to exploit | 0 |

## 3. Budget (heuristics)

- Educational, moderate pacing: about 1 non-hard transition per 20-30 s.
- Cinematic or slow storytelling: dissolves or dips allowed at scene changes only.
- Commercial: one signature motion graphic transition used consistently, plus hard cuts.
- Short-form fast-paced: punch-ins, whips, and speed ramps are normal, but keep most cuts hard so the effects stand out.
- If more than about 40% of transitions are not hard cuts, re-check.

## 4. Software notes

Names change between versions; treat these as starting points and verify in the user's software.

| Effect | Premiere Pro | DaVinci Resolve | CapCut | Final Cut Pro |
|---|---|---|---|---|
| Cross dissolve | Cross Dissolve | Cross Dissolve | Dissolve / Overlay transitions | Cross Dissolve |
| Dip to black | Dip to Black | Dip to Color Dissolve | Fade / Black Fade | Fade to Color |
| Punch-in zoom | Keyframe Scale in Effect Controls | Transform keyframes or Dynamic Zoom | Keyframe Scale or zoom animation | Transform keyframes |
| Speed ramp | Time Remapping | Retime Curve | Speed > Curve | Retime > Speed Ramp |
| J/L-cut | Unlink audio and trim separately | Unlink / trim audio separately | Detach audio, trim separately | Detach audio / expand audio |
| Whip pan | Motion blur + directional slide; add a whoosh | Same, using a Transform and motion blur | Slide-type transition + motion blur | Same |

## 5. Anti-patterns

- A different transition on every cut.
- Cross dissolves on fast narration.
- Glitch, spin, or 3D transitions on educational or serious content.
- Whip pans with no sound or no motion in the clips.
- Using speed ramps on talking heads.
