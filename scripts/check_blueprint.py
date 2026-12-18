#!/usr/bin/env python3
"""Consistency checker for B-Roll & Visual Cue Planner blueprints.

Usage:
    python check_blueprint.py <blueprint.md> [--csv out.csv] [--quiet]

Exit code 0 = no FAIL (WARNs allowed), 1 = at least one FAIL.
Only the Python standard library is used.
"""
import argparse
import csv
import re
import sys
from pathlib import Path

COLUMNS = ["ID", "Timestamp", "Original Script", "Visual Type", "B-Roll Description",
           "Camera Direction", "On-Screen Text", "Transition", "SFX / Audio", "Duration"]
VISUAL_TYPES = {"A-ROLL KEEP", "A-ROLL", "B-ROLL STOCK", "B-ROLL SELF-SHOT", "SCREEN REC",
                "MOTION GFX", "TEXT CARD", "IMAGE/STILL", "PRODUCT SHOT"}
TRANSITIONS = ["hard cut", "jump cut", "match cut", "j-cut", "l-cut", "cross dissolve",
               "dip to black", "whip pan", "speed ramp", "punch-in zoom", "mask transition",
               "motion graphic", "smash cut"]
INTENSITIES = {"low", "medium", "high"}
EMPTY = {"", "-", "—", "–", "none", "n/a"}
GENERIC = ["someone working", "person working", "people working", "people talking",
           "generic footage", "generic shot", "generic image", "show a person", "show someone",
           "person using", "business people"]
TS_RE = re.compile(r"~?\s*(\d+):(\d{2}(?:\.\d+)?)\s*[–—-]\s*~?\s*(\d+):(\d{2}(?:\.\d+)?)")
DUR_RE = re.compile(r"^\s*~?(\d+(?:\.\d+)?)\s*s\s*$")
PACE = {"fast": (1.0, 3.5), "moderate": (2.5, 6.5), "slow": (4.0, 12.0)}


class Report:
    def __init__(self):
        self.items = []

    def add(self, level, msg):
        self.items.append((level, msg))

    def count(self, level):
        return sum(1 for l, _ in self.items if l == level)


def split_sections(text):
    parts = {}
    matches = list(re.finditer(r"^#{2,3}\s*SECTION\s*(\d)\b.*$", text, re.M))
    for i, m in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        parts.setdefault(int(m.group(1)), text[m.start():end])
    order = [int(m.group(1)) for m in matches]
    return parts, order


def split_row(line):
    cells = re.split(r"(?<!\\)\|", line.strip())
    if cells and cells[0].strip() == "":
        cells = cells[1:]
    if cells and cells[-1].strip() == "":
        cells = cells[:-1]
    return [c.strip().replace("\\|", "|") for c in cells]


def to_sec(m, s):
    return int(m) * 60 + float(s)


def words(s):
    return re.findall(r"[A-Za-z0-9À-ÿ']+", s.lower())


def parse_table(sec3, rep):
    lines = [l for l in sec3.splitlines() if l.strip().startswith("|")]
    header_idx = None
    for i, l in enumerate(lines):
        if [c.strip() for c in split_row(l)] == COLUMNS:
            header_idx = i
            break
    if header_idx is None:
        rep.add("FAIL", "Section 3: shot table header not found or columns differ from the required 10 columns.")
        return []
    rows = []
    for l in lines[header_idx + 1:]:
        cells = split_row(l)
        if all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
            continue
        if len(cells) != len(COLUMNS):
            rep.add("FAIL", f"Section 3: row has {len(cells)} cells, expected {len(COLUMNS)}: {l[:60]}...")
            continue
        rows.append(dict(zip(COLUMNS, cells)))
    if not rows:
        rep.add("FAIL", "Section 3: no data rows in the shot table.")
    return rows


def check(path):
    rep = Report()
    text = Path(path).read_text(encoding="utf-8")
    parts, order = split_sections(text)

    for n in range(1, 7):
        if n not in parts:
            rep.add("FAIL", f"Missing SECTION {n}.")
    if order and order != sorted(order):
        rep.add("FAIL", "Sections are out of order.")
    if 3 not in parts:
        return rep, []

    rows = parse_table(parts[3], rep)
    if not rows:
        return rep, rows

    # IDs
    seen = set()
    for i, r in enumerate(rows, 1):
        m = re.fullmatch(r"S(\d{2,3})", r["ID"])
        if not m:
            rep.add("FAIL", f"Row {i}: ID '{r['ID']}' must look like S01.")
            continue
        if r["ID"] in seen:
            rep.add("FAIL", f"Duplicate ID {r['ID']}.")
        seen.add(r["ID"])
        if int(m.group(1)) != i:
            rep.add("WARN", f"{r['ID']}: ID not sequential at row {i} (fine for later parts of a chunked blueprint).")

    # timestamps and durations
    prev_end = None
    total = 0.0
    for i, r in enumerate(rows, 1):
        rid = r["ID"]
        ts = TS_RE.search(r["Timestamp"])
        dm = DUR_RE.match(r["Duration"])
        if not ts:
            rep.add("FAIL", f"{rid}: Timestamp '{r['Timestamp']}' not parseable (use ~0:00.0–0:03.5).")
            continue
        if not dm:
            rep.add("FAIL", f"{rid}: Duration '{r['Duration']}' not parseable (use 3.5s).")
            continue
        start, end = to_sec(ts.group(1), ts.group(2)), to_sec(ts.group(3), ts.group(4))
        dur = float(dm.group(1))
        if abs((end - start) - dur) > 0.15:
            rep.add("FAIL", f"{rid}: Duration {dur}s does not match timestamp span {end - start:.1f}s.")
        if prev_end is None:
            if start > 0.15:
                rep.add("WARN", f"{rid}: first row starts at {start:.1f}s, not 0 (fine for later parts of a chunked blueprint).")
        elif abs(start - prev_end) > 0.15:
            rep.add("FAIL", f"{rid}: starts at {start:.1f}s but previous row ended at {prev_end:.1f}s (gap or overlap).")
        if not r["Timestamp"].strip().startswith("~"):
            rep.add("WARN", f"{rid}: timestamp has no '~'; only valid for transcript-supplied timestamps.")
        prev_end = end
        total += dur

    # field content
    sfx_rows = 0
    non_hard = 0
    for r in rows:
        rid = r["ID"]
        if not r["Original Script"].strip():
            rep.add("FAIL", f"{rid}: Original Script is empty (use '(no narration)').")
        if r["Visual Type"].strip().upper() not in VISUAL_TYPES:
            rep.add("FAIL", f"{rid}: Visual Type '{r['Visual Type']}' not in vocabulary.")
        # transition
        tr = r["Transition"].lower()
        toks = [t.strip() for t in re.split(r"\+|/|,", tr) if t.strip()]
        for t in toks:
            if not any(t.startswith(v) for v in TRANSITIONS):
                rep.add("FAIL", f"{rid}: Transition '{t}' not in vocabulary.")
        if toks and not all(t.startswith("hard cut") for t in toks):
            non_hard += 1
        # SFX
        sfx = r["SFX / Audio"].strip()
        if sfx.lower() not in EMPTY:
            sfx_rows += 1
            for cue in [c for c in sfx.split(";") if c.strip()]:
                fields = [f.strip() for f in cue.split("·")]
                if len(fields) != 4:
                    rep.add("FAIL", f"{rid}: SFX cue needs 'what · when · why · intensity': '{cue.strip()[:50]}'.")
                elif fields[3].lower() not in INTENSITIES:
                    rep.add("FAIL", f"{rid}: SFX intensity '{fields[3]}' must be low, medium, or high.")
        # on-screen text
        ost = r["On-Screen Text"].strip()
        if ost.lower() not in EMPTY:
            for ov in [o for o in ost.split(";") if o.strip()]:
                clean = re.sub(r"\[.*?\]", "", ov)
                n = len(clean.split())
                if n > 8:
                    rep.add("WARN", f"{rid}: on-screen text has {n} words (>8): '{clean.strip()[:40]}'.")
                ow, sw = set(words(clean)), set(words(r["Original Script"]))
                if len(ow) > 5 and len(ow & sw) / len(ow) > 0.8:
                    rep.add("WARN", f"{rid}: on-screen text mostly copies the narration.")
        # description quality
        desc = r["B-Roll Description"].strip()
        vt = r["Visual Type"].strip().upper()
        low = desc.lower()
        for g in GENERIC:
            if g in low:
                rep.add("WARN", f"{rid}: generic phrase '{g}' in B-Roll Description.")
        if vt not in {"A-ROLL KEEP", "TEXT CARD"} and len(desc.split()) < 8:
            rep.add("WARN", f"{rid}: B-Roll Description is short ({len(desc.split())} words); add subject, action, context.")
        if vt == "A-ROLL KEEP" and "keep" not in low:
            rep.add("WARN", f"{rid}: A-ROLL KEEP row should say 'Keep A-roll; no cutaway' plus a reason.")

    n = len(rows)
    if n >= 5:
        ratio = sfx_rows / n
        if ratio >= 0.9:
            rep.add("FAIL", f"SFX in {sfx_rows}/{n} shots; the rule is not to put SFX in every shot.")
        elif ratio > 0.6:
            rep.add("WARN", f"SFX in {sfx_rows}/{n} shots ({ratio:.0%}); consider thinning.")
        tratio = non_hard / n
        if tratio > 0.4:
            rep.add("WARN", f"{non_hard}/{n} transitions are not hard cuts ({tratio:.0%}); check each is justified.")

    # repetition
    descs = [(r["ID"], set(words(r["B-Roll Description"]))) for r in rows
             if r["Visual Type"].strip().upper() not in {"A-ROLL KEEP", "TEXT CARD"}]
    for i in range(len(descs)):
        for j in range(i + 1, len(descs)):
            a, b = descs[i][1], descs[j][1]
            if a and b and len(a & b) / len(a | b) > 0.7:
                rep.add("WARN", f"{descs[i][0]} and {descs[j][0]} have near-identical descriptions (visual repetition).")
    run = 1
    for i in range(1, n):
        if rows[i]["Visual Type"].upper() == rows[i - 1]["Visual Type"].upper():
            run += 1
            if run == 4 and rows[i]["Visual Type"].upper() not in {"A-ROLL", "A-ROLL KEEP"}:
                rep.add("WARN", f"{rows[i]['ID']}: more than 3 consecutive '{rows[i]['Visual Type']}' shots.")
        else:
            run = 1

    # Section 1: target vs estimated
    s1 = parts.get(1, "")
    tgt = re.search(r"Target duration:?\**\s*~?(\d+(?:\.\d+)?)\s*s", s1, re.I)
    est = re.search(r"Estimated duration:?\**\s*~?(\d+(?:\.\d+)?)\s*s", s1, re.I)
    if not tgt:
        rep.add("FAIL", "Section 1: 'Target duration: NN s' line not found.")
    if not est:
        rep.add("FAIL", "Section 1: 'Estimated duration: NN s' line not found.")
    if tgt:
        t = float(tgt.group(1))
        diff = abs(total - t) / t
        if diff > 0.10:
            rep.add("FAIL", f"Sum of durations {total:.1f}s is {diff:.0%} from target {t:.0f}s (limit 10%).")
    if est and abs(float(est.group(1)) - total) > 2.0:
        rep.add("FAIL", f"Section 1 estimated duration {est.group(1)}s differs from the table sum {total:.1f}s by more than 2s.")
    if "creative suggestion" not in s1.lower():
        rep.add("WARN", "Section 1: missing the note that visuals are creative suggestions / availability unverified.")

    # pacing vs declared editing style
    avg = total / n
    m = re.search(r"(fast|moderate|slow)", s1, re.I)
    if m:
        lo, hi = PACE[m.group(1).lower()]
        if not (lo <= avg <= hi):
            rep.add("WARN", f"Average shot {avg:.1f}s is outside the usual {lo}-{hi}s for '{m.group(1).lower()}' pacing.")

    # implied speaking rate
    seen_scripts, wc = [], 0
    for r in rows:
        s = r["Original Script"].strip()
        if s.lower().startswith("(no narration"):
            continue
        if any(s in prev for prev in seen_scripts):
            continue
        seen_scripts.append(s)
        wc += len(words(s))
    if total > 0 and wc:
        wpm = wc / total * 60
        rep.add("INFO", f"{wc} narration words over {total:.1f}s implies about {wpm:.0f} wpm; {n} shots, average {avg:.1f}s.")
        if not (60 <= wpm <= 220):
            rep.add("WARN", f"Implied speaking rate {wpm:.0f} wpm is outside 60-220; re-check timing.")

    # section 4 / 3B coverage
    s4 = parts.get(4, "")
    for r in rows:
        if r["Visual Type"].strip().upper() in {"B-ROLL STOCK", "B-ROLL SELF-SHOT"} and r["ID"] not in s4:
            rep.add("FAIL", f"{r['ID']}: stock/self-shot row not listed in Section 4.")
    if "keywords" not in s4.lower():
        rep.add("WARN", "Section 4: no search keywords found.")
    s3 = parts[3]
    if "3B" not in s3:
        rep.add("WARN", "Section 3: no '3B — Shot Notes' subsection found.")
    else:
        for r in rows:
            if r["Visual Type"].strip().upper() in {"B-ROLL STOCK", "B-ROLL SELF-SHOT", "MOTION GFX", "SCREEN REC", "PRODUCT SHOT"}:
                if not re.search(rf"\*\*{r['ID']}\*\*", s3):
                    rep.add("WARN", f"{r['ID']}: no shot note in 3B.")

    # section 6
    s6 = parts.get(6, "")
    items = re.findall(r"^\s*-\s*\[[ xX]\]", s6, re.M)
    if len(items) < 8:
        rep.add("FAIL", f"Section 6: found {len(items)} checklist items, expected 8.")
    return rep, rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--csv", help="export the shot table to CSV")
    ap.add_argument("--quiet", action="store_true", help="only print summary")
    a = ap.parse_args()
    rep, rows = check(a.file)
    if not a.quiet:
        for level, msg in rep.items:
            print(f"[{level}] {msg}")
    print(f"RESULT: {'FAIL' if rep.count('FAIL') else 'PASS'} "
          f"({rep.count('FAIL')} fail, {rep.count('WARN')} warn, {len(rows)} rows) - {a.file}")
    if a.csv and rows:
        with open(a.csv, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=COLUMNS)
            w.writeheader()
            w.writerows(rows)
        print(f"CSV written: {a.csv}")
    sys.exit(1 if rep.count("FAIL") else 0)


if __name__ == "__main__":
    main()
