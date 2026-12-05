#!/usr/bin/env python3
"""Typography audit/fix for chapter prose.

Usage:
  python3 tools/typography.py            # report
  python3 tools/typography.py --fix      # curly apostrophes + collapsed spaces

Reports ASCII double quotes (which must be converted by hand so that opening and
closing marks pair correctly), double spaces, and spaced punctuation.
"""
import re
import sys
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
FIX = "--fix" in sys.argv


def body_lines(text):
    """Yield (index, line) for lines that are not comments."""
    for i, line in enumerate(text.splitlines()):
        if not line.lstrip().startswith("%"):
            yield i, line


for n in range(1, 81):
    path = ROOT / f"chapters/ch{n:02d}.ltx"
    text = path.read_text(encoding="utf-8")
    issues = []
    if '"' in text:
        issues.append(f'ASCII double quotes: {text.count(chr(34))}')
    if text.count("``") or text.count("''"):
        issues.append("TeX-style quote pairs")
    if re.search(r"[A-Za-z]'[A-Za-z]", text):
        issues.append("straight apostrophe in word")
    if re.search(r"  +", text):
        issues.append("double space")
    if re.search(r"\s+[,.;:!?]", text):
        issues.append("space before punctuation")
    if issues:
        print(f"ch{n:02d}: " + "; ".join(issues))

if FIX:
    changed = 0
    for n in range(1, 81):
        path = ROOT / f"chapters/ch{n:02d}.ltx"
        text = path.read_text(encoding="utf-8")
        new = re.sub(r"(?<=[A-Za-z])'(?=[A-Za-z])", "’", text)
        new = re.sub(r"(?<=[A-Za-z])'(\s|$)", "’\\1", new)  # possessive plural
        new = re.sub(r"^'", "‘", new, flags=re.M)
        new = re.sub(r" {2,}", " ", new)
        new = re.sub(r" +([,.;:!?])", r"\1", new)
        if new != text:
            path.write_text(new, encoding="utf-8")
            changed += 1
    print(f"fixed {changed} chapters")
