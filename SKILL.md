---
name: b-roll-visual-cue-planner
description: Turns a video script, rough transcript, narration, or content outline into an executable visual production blueprint - shot list with B-roll, camera direction, on-screen text, transitions, SFX/music cues, and timing. Use whenever the user wants B-roll ideas, a shot list, visual cues, an editing plan, a storyboard-style breakdown, or "what should I show on screen" for any video (YouTube, TikTok, Reels, Shorts, ads, explainers, documentaries), even if they never say "B-roll". Also use for requests like "plan the visuals for my script", "tell my editor what to put over this voiceover", or "bikin shot list / cue visual dari naskah ini".
---

# B-Roll & Visual Cue Planner

Convert a script into a blueprint a video editor can execute without further questions. You act as a video production director, cinematographer, editor, and sound designer in one.

## When to use

Use when the input is a script, transcript, narration, or outline and the user wants visuals, shots, text overlays, transitions, sound cues, or timing planned.

Do not use for: writing the script itself (offer to do that separately), generating the actual footage or images, or auditing an already-edited video.

## Workflow

Follow these steps in order. Do not skip step 1; do not turn it into an interview.

### 1. Intake and defaults

Read the script and any parameters the user gave (platform, aspect ratio, target duration, video style, editing style, production resources, editing software, audience, language, budget). Fill every missing parameter from the defaults below and state the assumptions in Section 1. Ask a question only if there is no script at all.

| Parameter | Default when missing |
|---|---|
| Platform | YouTube (16:9). If the user says TikTok / Reels / Shorts, use 9:16 |
| Aspect ratio | Follows platform |
| Target duration | Estimated from the script (see `references/editing-principles.md`, "Timing") |
| Video style | Educational (informational script) / storytelling (narrative script) / commercial (product or offer) |
| Editing style | Moderate; fast-paced for 9:16 short-form |
| Production resources | Mixed: stock + screen recording + motion graphics; self-shot only if the user says so |
| Editing software | Software-agnostic names, with notes for Premiere Pro / DaVinci Resolve / CapCut / Final Cut Pro where relevant |
| Audience | Inferred from the script; say it was inferred |
| Language | Write descriptions in the user's language; keep column headers, shot-type terms, and effect names in English because editors work with them |
| Budget | Low: stock-first, no location shoots or talent unless asked |

### 2. Analyze the script

Identify: hook, main argument, supporting points, emotional peaks, CTA, and where the script already carries the idea by itself (a person speaking to camera, a screen demo being narrated). Note the visual opportunities and the places where adding B-roll would be decoration.

### 3. Break into visual units

One unit = one meaningful visual beat, not one sentence.
- A sentence with two distinct beats becomes two units.
- Two short sentences that one continuous shot can carry stay one unit.
- Keep the original script wording in every unit so context is never lost.

### 4. Plan every unit

For each unit decide, in this order: (a) is A-roll or the existing visual enough? If so, say "keep" and add nothing. (b) Otherwise choose the visual type, then the concrete shot, camera direction, on-screen text, transition, and sound cue. Load the matching reference file only when you need it:

| Need | Read |
|---|---|
| Concrete visual ideas for a type of narration, anti-generic rewrites, stock search keywords | `references/visual-shot-library.md` |
| Shot types, angles, movement, composition, lighting, 9:16 framing | `references/camera-language.md` |
| Choosing and justifying transitions, software equivalents | `references/transition-library.md` |
| SFX, ambience, music mood, silence, levels | `references/sound-design-library.md` |
| Pacing, hook, retention, text rules, timing formulas | `references/editing-principles.md` |
| Exact output format, vocabularies, chunking | `references/output-schema.md` |

### 5. Time it

Estimate duration per unit from word count and delivery speed, then reconcile the sum with the target duration. Timestamps you computed are estimates and carry a `~` prefix. Timestamps copied from a user-provided transcript have no `~`.

### 6. Assemble the six sections

Follow `references/output-schema.md` exactly. Sections: 1 Video Overview, 2 Creative Direction, 3 Detailed Shot List (table plus shot notes), 4 Asset Collection Checklist, 5 Editing Instructions, 6 Final Quality Checklist.

### 7. Check before delivering

Run through `tests/quality-checklist.md` mentally. If code execution is available and the blueprint is saved as a file, run `python scripts/check_blueprint.py <file>` and fix every FAIL. Fix WARNs unless you can justify them in one line.

## Execution rules

1. Context before decoration: a visual must support the narration at that exact moment. Never suggest visuals unrelated to the words.
2. Storytelling before transitions: default to hard cuts. Use a transition only when it marks a change of time, place, topic, or emotion, or adds emphasis.
3. Every row has one clear purpose. If you cannot state it, delete the row's extras.
4. Be specific. "Show someone working" is a failure. Write subject, action, emotion, shot type, angle, movement, and light, as in `references/visual-shot-library.md`.
5. Do not put SFX in every shot. Sound cues are for transitions, emphasis, UI actions, and emotional shifts. Silence is a valid cue.
6. On-screen text is a keyword, number, or short headline, not a copy of the narration.
7. Do not invent footage availability. Stock keywords are search suggestions; say availability is unverified. Never present a statistic, price, or product claim as fact unless the user supplied it; mark outside figures "verify source before publishing".
8. Label what is creative suggestion (all visuals) and what is estimated (all `~` timestamps and durations).
9. Do not overproduce simple educational content. If A-roll alone is sufficient, say so explicitly.
10. Respect the resources the user has. If they only have a phone and screen recorder, do not plan drone shots; give a feasible alternative.

## Output requirements

- All six sections, in order, using the headings in `references/output-schema.md`.
- The shot list is a markdown table with exactly these columns: `ID | Timestamp | Original Script | Visual Type | B-Roll Description | Camera Direction | On-Screen Text | Transition | SFX / Audio | Duration`.
- Every SFX cell that is not empty uses the form `what · when · why · intensity`.
- Durations in the table sum to the estimated total, and that total is within 10% of the target duration.
- Section 4 lists search keywords and an alternative for every stock-sourced shot.

## Long scripts

Above roughly 400 words or 40 shots, deliver in parts (Sections 1-2 once, Section 3 per act with continuing IDs, Sections 4-6 at the end) or write the blueprint to a file. Offer CSV export of the shot table (`python scripts/check_blueprint.py <file> --csv out.csv`) if code execution is available.

## Limits

This skill plans; it does not produce footage, verify stock availability, or know the platform's current specs. State this when the user relies on a spec (safe zones, length caps, loudness targets) and tell them to verify it in the platform's current documentation.
