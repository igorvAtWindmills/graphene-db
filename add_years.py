#!/usr/bin/env python3
"""
add_years.py
Adds (year) after every [[wiki-link]] that refers to a movie or TV entry,
across all files in the graphene KB.

- Builds title→year from movies/ and tv/ (filename year OR frontmatter year:)
- For each [[Title]] link without a year already showing, appends (year)
- Skips [[Title (year)]] (year inside link) and [[Title]] (year) (year already after)
- Writes files in-place; prints a summary of changes
"""

import os
import re
from pathlib import Path

GRAPHENE = Path("/home/igorv/graphene-db/graphene")

# ── 1. Build title → year mapping ────────────────────────────────────────────

def year_from_stem(stem: str):
    """Extract year from filename stem like 'Raging Bull (1980)'."""
    m = re.search(r'\((\d{4}(?:[-–]\d{2,4})?)\)', stem)
    if m:
        # take first 4-digit year
        return int(m.group(1)[:4])
    return None

def year_from_frontmatter(text: str):
    """Extract year: YYYY from YAML frontmatter."""
    m = re.search(r'^year:\s*(\d{4})', text, re.MULTILINE)
    return int(m.group(1)) if m else None

def build_map():
    """Return dict: normalised_title → year, covering movies and tv."""
    mapping = {}

    for category in ("movies", "tv"):
        cat = GRAPHENE / category
        if not cat.exists():
            continue
        for f in sorted(cat.iterdir()):
            if f.suffix != ".md":
                continue
            stem = f.stem

            # year from filename first
            year = year_from_stem(stem)

            # fall back to frontmatter
            if year is None:
                try:
                    year = year_from_frontmatter(f.read_text(encoding="utf-8"))
                except Exception:
                    pass

            if year is None:
                continue

            # normalised title = stem minus any (year) suffix
            title = re.sub(r'\s*\(\d{4}(?:[-–]\d{2,4})?\)\s*$', '', stem).strip()

            # store both the normalised title and the full stem
            mapping[title] = year
            mapping[stem] = year

    return mapping


# ── 2. Patch [[links]] in a single file's content ────────────────────────────

LINK_RE = re.compile(r'\[\[([^\]]+)\]\]')
YEAR_AFTER_RE = re.compile(r'^\s*\(\d{4}(?:[-–]\d{2,4})?\)')
YEAR_INSIDE_RE = re.compile(r'\(\d{4}(?:[-–]\d{2,4})?\)')


def patch_content(content: str, title_year: dict) -> str:
    """Return content with (year) appended after bare [[links]] to movies/TV."""
    parts = []
    prev = 0

    for m in LINK_RE.finditer(content):
        link_text = m.group(1)          # text inside [[ ]]
        start, end = m.start(), m.end()

        parts.append(content[prev:start])

        # skip if year already inside the link
        if YEAR_INSIDE_RE.search(link_text):
            parts.append(m.group(0))
            prev = end
            continue

        # skip if year already immediately after the link
        after = content[end:]
        if YEAR_AFTER_RE.match(after):
            parts.append(m.group(0))
            prev = end
            continue

        # look up year
        year = title_year.get(link_text) or title_year.get(link_text.strip())

        if year:
            parts.append(m.group(0) + f' ({year})')
        else:
            parts.append(m.group(0))

        prev = end

    parts.append(content[prev:])
    return "".join(parts)


# ── 3. Walk the whole KB ──────────────────────────────────────────────────────

def main():
    print("Building title → year mapping …")
    title_year = build_map()
    print(f"  {len(title_year)} entries (movies + TV)")

    changed = 0
    skipped = 0

    for cat_dir in sorted(GRAPHENE.iterdir()):
        if not cat_dir.is_dir():
            continue
        for f in sorted(cat_dir.iterdir()):
            if f.suffix != ".md":
                continue
            try:
                original = f.read_text(encoding="utf-8")
            except Exception as e:
                print(f"  [read error] {f}: {e}")
                continue

            patched = patch_content(original, title_year)

            if patched != original:
                f.write_text(patched, encoding="utf-8")
                # count how many links were changed
                n = patched.count("]]") - original.count("]]")  # rough proxy
                print(f"  updated  {f.relative_to(GRAPHENE)}")
                changed += 1
            else:
                skipped += 1

    print(f"\nDone.  {changed} files updated,  {skipped} unchanged.")


if __name__ == "__main__":
    main()
