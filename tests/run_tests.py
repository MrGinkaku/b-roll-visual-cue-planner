#!/usr/bin/env python3
"""Regression tests for scripts/check_blueprint.py.

1. Every example under ../examples must have no FAIL.
2. Each mutation below injects one defect into a copy of the educational example
   and the checker must report the expected level and message.

Run: python tests/run_tests.py   (from the skill root)
"""
import re
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import check_blueprint as cb  # noqa: E402

BASE = (ROOT / "examples" / "educational-video.md").read_text(encoding="utf-8")


def run(text):
    with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as f:
        f.write(text)
        name = f.name
    rep, _ = cb.check(name)
    Path(name).unlink()
    return rep


def row_line(text, rid):
    return [l for l in text.splitlines() if l.startswith(f"| {rid} |")][0]


def mutate_row(text, rid, col, new):
    line = row_line(text, rid)
    cells = cb.split_row(line)
    cells[cb.COLUMNS.index(col)] = new
    return text.replace(line, "| " + " | ".join(cells) + " |")


MUTATIONS = [
    ("missing section 6", lambda t: t.replace("## SECTION 6 — Final Quality Checklist", "## Notes"), "FAIL", "Missing SECTION 6"),
    ("timestamp gap", lambda t: mutate_row(t, "S05", "Timestamp", "~0:18.0–0:22.0"), "FAIL", "gap or overlap"),
    ("duration mismatch", lambda t: mutate_row(t, "S03", "Duration", "4.0s"), "FAIL", "does not match timestamp span"),
    ("malformed SFX", lambda t: mutate_row(t, "S14", "SFX / Audio", "UI click"), "FAIL", "needs 'what"),
    ("bad intensity", lambda t: mutate_row(t, "S14", "SFX / Audio", "Soft UI click · when the button appears · cues the action · loud"), "FAIL", "must be low, medium, or high"),
    ("unknown transition", lambda t: mutate_row(t, "S06", "Transition", "Spin zoom"), "FAIL", "not in vocabulary"),
    ("invalid visual type", lambda t: mutate_row(t, "S06", "Visual Type", "VIDEO"), "FAIL", "Visual Type"),
    ("target mismatch", lambda t: t.replace("Target duration: 60 s", "Target duration: 90 s"), "FAIL", "from target"),
    ("column renamed", lambda t: t.replace("| Camera Direction |", "| Camera |"), "FAIL", "header not found"),
    ("empty script cell", lambda t: mutate_row(t, "S02", "Original Script", ""), "FAIL", "Original Script is empty"),
    ("stock row missing from section 4", lambda t: re.sub(r"- \[ \] S09 —.*\n", "", t), "FAIL", "not listed in Section 4"),
    ("only 7 checklist items", lambda t: t.replace("- [x] Ending supports the CTA", "Ending supports the CTA").replace("- [x] On-screen", "- [x] On-screen"), "FAIL", "checklist items"),
    ("sfx on every row", lambda t: "\n".join(
        ("| " + " | ".join([c if cb.COLUMNS[i] != "SFX / Audio" else "Tick · on cut · test · low" for i, c in enumerate(cb.split_row(l))]) + " |")
        if re.match(r"\| S\d\d \|", l) else l for l in t.splitlines()), "FAIL", "not to put SFX in every shot"),
    ("generic description", lambda t: mutate_row(t, "S07", "B-Roll Description", "Show someone working at a desk in an office all day long."), "WARN", "generic phrase"),
    ("long on-screen text", lambda t: mutate_row(t, "S09", "On-Screen Text", "Over fifty percent of all mobile visitors leave after three seconds of waiting"), "WARN", "words (>8)"),
    ("narration copied to text", lambda t: mutate_row(t, "S12", "On-Screen Text", "Fix these three things and the same ad budget can start"), "WARN", "copies the narration"),
    ("missing tilde", lambda t: mutate_row(t, "S02", "Timestamp", "0:05.0–0:07.0"), "WARN", "no '~'"),
    ("short description", lambda t: mutate_row(t, "S11", "B-Roll Description", "Crowd walking."), "WARN", "short"),
]


def main():
    failures = 0
    for f in sorted((ROOT / "examples").glob("*.md")):
        rep, rows = cb.check(str(f))
        ok = rep.count("FAIL") == 0
        print(f"[{'ok' if ok else 'XX'}] example passes with no FAIL: {f.name} ({len(rows)} rows, {rep.count('WARN')} warn)")
        failures += 0 if ok else 1
    rep = run(BASE)
    ok = rep.count("FAIL") == 0 and rep.count("WARN") == 0
    print(f"[{'ok' if ok else 'XX'}] unmodified base example is clean")
    failures += 0 if ok else 1
    for name, fn, level, needle in MUTATIONS:
        rep = run(fn(BASE))
        hit = any(l == level and needle in m for l, m in rep.items)
        print(f"[{'ok' if hit else 'XX'}] detects: {name} -> {level} '{needle}'")
        failures += 0 if hit else 1
    print(f"\n{'ALL TESTS PASSED' if not failures else str(failures) + ' TEST(S) FAILED'}")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
