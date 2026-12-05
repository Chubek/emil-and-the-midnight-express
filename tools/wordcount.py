#!/usr/bin/env python3
"""Prose word counter for chapters. Usage: wordcount.py NN [NN ...]

Counts narrative/dialogue words only: comment lines, \\ChapterPlan, labels,
environment wrappers and other control sequences are stripped first.
"""
import re
import sys
import pathlib

INTRO = re.compile(r"\\(?:begin|end)\{[^}]*\}")
HEAD = re.compile(r"\\(?:label|EmilChapter|EmilPart)\{[^}]*\}")
OPENING = re.compile(r"\\Opening\{[^}]*\}\{[^}]*\}")
COMMAND = re.compile(r"\\[A-Za-z]+\*?")
PLAN = re.compile(r"\\ChapterPlan\{(?:[^{}]|\{[^{}]*\})*\}")


def prose(path):
    text = pathlib.Path(path).read_text(encoding="utf-8")
    lines = [ln for ln in text.splitlines() if not ln.lstrip().startswith("%")]
    text = "\n".join(lines)
    text = PLAN.sub(" ", text)
    text = INTRO.sub(" ", text)
    text = HEAD.sub(" ", text)
    text = OPENING.sub(" ", text)
    text = COMMAND.sub(" ", text)
    text = text.replace("{", " ").replace("}", " ").replace("~", " ")
    text = re.sub(r"---?", " ", text)
    words = [w for w in re.split(r"\s+", text) if re.search(r"[0-9A-Za-zÀ-ÿ]", w)]
    return len(words)


def main():
    args = sys.argv[1:]
    if not args:
        args = [f"{n:02d}" for n in range(1, 81)]
    total = 0
    bad = []
    for a in args:
        n = int(a)
        path = pathlib.Path(f"chapters/ch{n:02d}.ltx")
        words = prose(path)
        total += words
        flag = "" if 450 <= words <= 550 else "  <-- OUT OF RANGE"
        if flag:
            bad.append(n)
        print(f"ch{n:02d}: {words:4d}{flag}")
    print(f"total: {total}")
    if bad:
        print("out of range: " + ", ".join(f"{n:02d}" for n in bad))


if __name__ == "__main__":
    main()
