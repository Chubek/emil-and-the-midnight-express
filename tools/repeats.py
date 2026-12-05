#!/usr/bin/env python3
"""Find repeated phrases across chapters (copyediting aid).

Usage: python3 tools/repeats.py [n]

Prints n-grams (default 5) that occur in two or more chapters, ignoring very
common English collocations via a short stop-list. This catches accidental
verbal formulae, not deliberate motifs.
"""
import re
import sys
import pathlib
from collections import defaultdict

ROOT = pathlib.Path(__file__).resolve().parent.parent
N = int(sys.argv[1]) if len(sys.argv) > 1 else 5

STOP = {
    ("of", "the"), ("in", "the"), ("to", "the"), ("on", "the"), ("at", "the"),
    ("and", "the"), ("for", "the"), ("with", "the"), ("from", "the"),
    ("it", "was"), ("he", "had"), ("she", "had"), ("that", "he"), ("that", "she"),
    ("did", "not"), ("was", "not"), ("had", "been"), ("would", "have"),
    ("out", "of"), ("one", "of"), ("as", "if"), ("he", "was"), ("she", "was"),
    ("i", "do"), ("i", "am"), ("you", "are"), ("it", "is"), ("there", "was"),
}


def words(path):
    text = path.read_text(encoding="utf-8")
    lines = [ln for ln in text.splitlines() if not ln.lstrip().startswith("%")]
    text = "\n".join(lines)
    text = re.sub(r"\\[A-Za-z]+\*?(\[[^\]]*\])?", " ", text)
    text = re.sub(r"[{}~]", " ", text)
    text = text.lower().replace("’", "'")
    return [w for w in re.findall(r"[a-z']+", text)]


index = defaultdict(set)
example = {}
for n in range(1, 81):
    path = ROOT / f"chapters/ch{n:02d}.ltx"
    toks = words(path)
    for i in range(len(toks) - N + 1):
        gram = tuple(toks[i:i + N])
        if gram[0] in {"the", "a", "and", "of", "to", "in", "it", "he", "she"}:
            continue
        if any(bigram in STOP for bigram in zip(gram, gram[1:])):
            continue
        index[gram].add(n)
        example.setdefault(gram, " ".join(gram))

hits = [(sorted(chs), g) for g, chs in index.items() if len(chs) > 1]
for chs, g in sorted(hits, key=lambda x: (-len(x[0]), x[0])):
    print(f"{','.join(f'{c:02d}' for c in chs):<18} {' '.join(g)}")
print(f"\n{N}-grams repeated across chapters: {len(hits)}")
