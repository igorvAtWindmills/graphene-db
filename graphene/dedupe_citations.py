#!/usr/bin/env python3
"""
Consolidate duplicate citation footnotes in Markdown files.
Multiple [^N] pointing to the same URL → all collapse to the lowest-numbered one.
Then renumber all footnotes sequentially from [^1] by order of first appearance.
"""

import re
from pathlib import Path

VAULT = Path("/home/igorv/void/w/graphene")

DEFN_RE = re.compile(r"^\[\^(\d+)\]:\s*(.+)$")
REF_RE  = re.compile(r"\[\^(\d+)\]")


def process(text: str) -> str:
    lines = text.split("\n")

    # --- Pass 1: collect all definitions ---
    num_to_url: dict[int, str] = {}
    for line in lines:
        m = DEFN_RE.match(line)
        if m:
            num_to_url[int(m.group(1))] = m.group(2).strip()

    if not num_to_url:
        return text

    # For each URL, canonical = lowest footnote number that uses it
    url_to_canonical: dict[str, int] = {}
    for num, url in sorted(num_to_url.items()):
        url_to_canonical.setdefault(url, num)

    num_to_canonical: dict[int, int] = {
        num: url_to_canonical[url] for num, url in num_to_url.items()
    }

    # --- Pass 2: rewrite lines ---
    new_lines: list[str] = []
    seen_defs: set[int] = set()

    for line in lines:
        defn_m = DEFN_RE.match(line)
        if defn_m:
            num = int(defn_m.group(1))
            canonical = num_to_canonical.get(num, num)
            if canonical == num and num not in seen_defs:
                new_lines.append(line)
                seen_defs.add(num)
            # else: duplicate definition — drop it
        else:
            def remap(m: re.Match) -> str:
                n = int(m.group(1))
                return f"[^{num_to_canonical.get(n, n)}]"
            new_lines.append(REF_RE.sub(remap, line))

    text = "\n".join(new_lines)

    # --- Pass 3: renumber sequentially by first appearance ---
    # Collect unique ref numbers in document order
    seen: set[int] = set()
    ordered: list[int] = []
    for m in REF_RE.finditer(text):
        n = int(m.group(1))
        if n not in seen:
            ordered.append(n)
            seen.add(n)

    if not ordered:
        return text

    old_to_new = {old: new for new, old in enumerate(ordered, 1)}

    # Only bother if renumbering actually changes something
    if all(k == v for k, v in old_to_new.items()):
        return text

    # Two-pass to avoid collisions (e.g. [^2]→[^1] while [^1] still exists)
    text = REF_RE.sub(lambda m: f"[^T{old_to_new.get(int(m.group(1)), int(m.group(1)))}]", text)
    text = re.sub(r"\[\^T(\d+)\]", r"[^\1]", text)

    # Trim trailing blank lines
    stripped = text.rstrip("\n")
    return stripped + "\n"


def main():
    changed = 0
    for path in sorted(VAULT.rglob("*.md")):
        if path.name == "dedupe_citations.py":
            continue
        original = path.read_text(encoding="utf-8")
        updated = process(original)
        if updated != original:
            path.write_text(updated, encoding="utf-8")
            changed += 1
            print(f"  ✓ {path.relative_to(VAULT)}")

    print(f"\nDone. {changed} files updated.")


if __name__ == "__main__":
    main()
