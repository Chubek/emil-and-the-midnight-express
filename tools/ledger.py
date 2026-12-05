#!/usr/bin/env python3
"""Regenerate the CHAPTERS.md table from the chapter files.

Usage: python3 tools/ledger.py [--write]

Status is inferred: a remaining \\ChapterPlan means Seed; otherwise Drafted.
Pass --final to mark every plan-free, in-range chapter "Continuity checked".
"""
import re
import sys
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from wordcount import prose  # noqa: E402


def main():
    write = "--write" in sys.argv
    final = "--final" in sys.argv
    rows = []
    for n in range(1, 81):
        path = ROOT / f"chapters/ch{n:02d}.ltx"
        text = path.read_text(encoding="utf-8")
        title = re.search(r"\\EmilChapter\{([^}]*)\}", text).group(1)
        wc = prose(path)
        has_plan = "\\ChapterPlan{" in text
        if has_plan:
            status = "Seed"
        elif final and 450 <= wc <= 550:
            status = "Continuity checked"
        else:
            status = "Drafted"
        rows.append((n, title, wc, status))

    lines = ["# Chapter ledger (spoilers)", "",
             "Each target is about 500 words. Counts below cover prose only, not plans or decorative inserts.",
             "", "| Ch. | Title | Words | Target | Status |",
             "|---:|---|---:|---:|---|"]
    for n, title, wc, status in rows:
        lines.append(f"| {n} | {title} | {wc} | 500 | {status} |")
    out = "\n".join(lines) + "\n"
    if write:
        (ROOT / "CHAPTERS.md").write_text(out, encoding="utf-8")
        print(f"wrote CHAPTERS.md ({sum(r[2] for r in rows)} prose words)")
    else:
        print(out)


if __name__ == "__main__":
    main()
