# B-Roll & Visual Cue Planner

An AI Skill that turns a script, rough transcript, narration, or outline into a visual production blueprint: what to show on screen, which camera shots to use, what text to add, which transitions and sound cues to place, and how long each part lasts. A video editor should be able to work from the output without asking follow-up questions.

This is a Claude Skill (instructions plus reference files plus one optional helper script). It is not a web application and it does not generate or fetch footage.

## What you get

For every script the skill produces six sections:

1. Video Overview (concept, message, audience, platform, duration, assumptions)
2. Creative Direction (mood, color, camera language, typography, music, rhythm)
3. Detailed Shot List (a 10-column table, plus a shot-notes list with composition, lighting, alternatives, and stock keywords)
4. Asset Collection Checklist (A-roll, B-roll, stock, images, icons, graphics, SFX, music, search keywords)
5. Editing Instructions (sequence, pacing, continuity, audio sync, text animation, emphasis)
6. Final Quality Checklist (eight checks)

Shot table columns: `ID | Timestamp | Original Script | Visual Type | B-Roll Description | Camera Direction | On-Screen Text | Transition | SFX / Audio | Duration`.

## Folder structure

```
b-roll-visual-cue-planner/
├── SKILL.md                      Entry point: triggers, workflow, rules
├── README.md                     This file
├── references/
│   ├── output-schema.md          Exact output format and vocabularies
│   ├── visual-shot-library.md    Visual ideas by narration type, keyword rules
│   ├── camera-language.md        Shot types, angles, movement, framing, light
│   ├── transition-library.md     Transitions, when to use them, software names
│   ├── sound-design-library.md   SFX, ambience, music, silence, levels
│   └── editing-principles.md     Pacing, hook, text rules, timing formulas
├── examples/                     Four complete example outputs
│   ├── educational-video.md      YouTube, 16:9, 60 s
│   ├── storytelling-video.md     Cinematic, 16:9, 45 s
│   ├── commercial-video.md       Product promo, 1:1, 30 s
│   └── short-form-video.md       TikTok, 9:16, 18 s
├── scripts/
│   └── check_blueprint.py        Optional format and consistency checker, CSV export
└── tests/
    ├── test-cases.md             Test cases (4 executed, 11 specified)
    ├── quality-checklist.md      Review checklist and scoring rubric
    ├── run_tests.py              Regression tests for the checker
    └── validation-results.md     What was tested, what was found, what is not verified
```

## Installation

Check the current Anthropic documentation for exact steps; menus and requirements change.

- **Claude.ai / desktop app**: upload `b-roll-visual-cue-planner.skill` (or the zip) where you manage skills in Claude's settings. Some plans or organizations restrict custom skills.
- **Claude Code**: copy the `b-roll-visual-cue-planner/` folder into `~/.claude/skills/` (personal) or `.claude/skills/` in a project.
- **Other marketplaces or runtimes**: follow that platform's submission rules; only `SKILL.md` frontmatter keys `name` and `description` are used here.

The helper script needs Python 3 and nothing else. If your environment has no code execution, the skill still works; it just cannot run the checker.

## Usage

Paste a script and, optionally, any of these parameters (all optional; missing ones get defaults that are stated in Section 1):

- Platform (YouTube, TikTok, Instagram Reels, Shorts, other) and aspect ratio (16:9, 9:16, 1:1)
- Target duration
- Video style (cinematic, documentary, educational, commercial, storytelling, UGC, minimalist, custom)
- Editing style (fast-paced, moderate, slow-paced)
- Production resources (stock, self-recorded, screen recording, motion graphics, mixed)
- Editing software (Premiere Pro, DaVinci Resolve, CapCut, Final Cut Pro, other)
- Target audience, language, budget

Example prompts:

> Plan the B-roll and visual cues for this script. TikTok, 9:16, about 20 seconds, fast-paced, I film myself and screen-record. Editing in CapCut.
>
> Bikin shot list lengkap dari naskah ini untuk YouTube, 16:9, durasi 3 menit, gaya edukasi, stok footage saja.

Long scripts (roughly 400 words or more) are delivered in parts or as a file.

## Checking a blueprint

```
python scripts/check_blueprint.py blueprint.md
python scripts/check_blueprint.py blueprint.md --csv shots.csv
python tests/run_tests.py
```

The checker validates structure and internal consistency (columns, IDs, contiguous timestamps, durations, vocabularies, SFX format, section coverage, totals vs target). It does not judge whether the visuals are good.

## Conventions used in outputs

- `~` before a timestamp means estimated from word count. Timestamps copied from a user transcript have no `~`.
- All visuals are creative suggestions. Stock keywords are search ideas; availability and licensing are never verified.
- External statistics are flagged `[verify source]`; product claims the user did not supply are flagged `[verify claim]`.
- SFX cells read `what · when · why · intensity`.

## Limitations

- Plans only. It does not generate video, images, or audio, and it cannot check stock libraries.
- Duration estimates are rule-of-thumb. Give the skill the real voiceover length or a timestamped transcript for accuracy.
- Platform specifications (safe zones, length limits, loudness targets) are approximations. Verify them with the platform's current documentation.
- See `tests/validation-results.md` for what was and was not tested.

## Extending

- New domain knowledge goes into `references/` and is referenced from the table in `SKILL.md` step 4.
- New output fields go into `references/output-schema.md` first, then `scripts/check_blueprint.py` (the `COLUMNS` and vocabulary constants), then the examples.
- Keep `SKILL.md` short; it loads every time the skill triggers.
