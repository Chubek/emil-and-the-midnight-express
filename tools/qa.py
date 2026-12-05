#!/usr/bin/env python3
"""Whole-manuscript QA for *Emil and the Midnight Express*.

Usage: python3 tools/qa.py [--strict]

Checks, per chapter: leftover plans, prose word count, label/heading, quote
balance, and a list of anachronisms/Americanisms that have bitten this project
before. Exit status 1 if --strict and any hard failure is found.
"""
import re
import sys
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
CHAPTERS = sorted((ROOT / "chapters").glob("ch*.ltx"))

AMERICAN = {
    "gotten": "got",
    "sidewalk": "pavement",
    "mom": "mum",
    "color": "colour",
    "realize": "realise",
    "realized": "realised",
    "organize": "organise",
    "organized": "organised",
    "apologize": "apologise",
    "apologized": "apologised",
    "recognize": "recognise",
    "recognized": "recognised",
    "center": "centre",
    "theater": "theatre",
    "gray": "grey",
    "traveled": "travelled",
    "traveling": "travelling",
    "defense": "defence",
    "offense": "offence",
    "favorite": "favourite",
    "neighborhood": "neighbourhood",
    "jewelry": "jewellery",
    "pajamas": "pyjamas",
    "tire": "tyre",
    "vacation": "holiday",
    "candy": "sweets",
    "railroad": "railway",
    "flashlight": "torch",
    "elevator": "lift",
    "apartment": "flat",
}
MODERN = ["okay", "ok", "kids", "guys", "teenager", "phone call", "cctv",
          "internet", "email", "mobile", "smartphone", "photocopier",
          "fingerprint", "dna", "walkie", "radio car", "siren"]


def prose(path):
    text = path.read_text(encoding="utf-8")
    lines = [ln for ln in text.splitlines() if not ln.lstrip().startswith("%")]
    body = "\n".join(lines)
    body = re.sub(r"\\ChapterPlan\{(?:[^{}]|\{[^{}]*\})*\}", " ", body)
    body = re.sub(r"\\(?:begin|end)\{[^}]*\}", " ", body)
    body = re.sub(r"\\(?:label|EmilChapter|EmilPart)\{[^}]*\}", " ", body)
    body = re.sub(r"\\Opening\{[^}]*\}\{[^}]*\}", " ", body)
    body = re.sub(r"\\[A-Za-z]+\*?", " ", body)
    body = body.replace("{", " ").replace("}", " ").replace("~", " ")
    body = re.sub(r"---?", " ", body)
    return body


def words(body):
    return [w for w in re.split(r"\s+", body) if re.search(r"[0-9A-Za-zÀ-ÿ]", w)]


def main():
    strict = "--strict" in sys.argv
    hard = 0
    total = 0
    rows = []
    for path in CHAPTERS:
        n = int(path.stem[2:])
        raw = path.read_text(encoding="utf-8")
        body = prose(path)
        wc = len(words(body))
        total += wc
        issues = []
        if "\\ChapterPlan{" in raw:
            issues.append("plan remains")
        if not re.search(r"\\EmilChapter\{[^}]+\}", raw):
            issues.append("no chapter heading")
        if f"\\label{{ch:{n:02d}}}" not in raw:
            issues.append("label wrong/missing")
        if "CONTINUATION" in raw:
            issues.append("continuation marker")
        if not (450 <= wc <= 550):
            issues.append(f"words {wc}")
        if raw.count("“") != raw.count("”"):
            issues.append(f"quote marks {raw.count('“')}/{raw.count('”')}")
        low = body.lower()
        for bad, good in AMERICAN.items():
            if re.search(rf"\b{bad}\b", low):
                issues.append(f"{bad}->{good}")
        for term in MODERN:
            if re.search(rf"\b{re.escape(term)}\b", low):
                issues.append(f"modern:{term}")
        if issues:
            hard += 1
        rows.append((n, wc, issues))

    for n, wc, issues in rows:
        mark = "ok " if not issues else "!! "
        print(f"{mark}ch{n:02d} {wc:4d}" + ("" if not issues else "  " + "; ".join(issues)))
    print(f"\ntotal prose words: {total}")
    flagged = [n for n, _wc, issues in rows if issues]
    print(f"chapters with issues: {len(flagged)}" +
          (f" ({', '.join(f'{n:02d}' for n in flagged)})" if flagged else ""))
    if strict and hard:
        sys.exit(1)


if __name__ == "__main__":
    main()
