"""Scores the normalizer on the second 1,000-case set (normalizer_set_v2.py).

Spelling variants are equal (see canon). Time cases pass when no digits,
colons or Latin letters remain, since several time phrasings are correct.
"""

import collections
import re
import unicodedata

from normalizer import normalize
from normalizer_set_v2 import build_v2
from test_normalizer_set import canon as canon_v1

LAKH = re.compile(r"লক্ষ")


def canon(s: str) -> str:
    return LAKH.sub("লাখ", canon_v1(unicodedata.normalize("NFC", s)))


def category(src: str, expected) -> str:
    if expected is None:
        return "time"
    if "সভা হবে" in src and any(c.isascii() and c.isalpha() for c in src):
        return "english-month"
    if "টাকা" in src:
        return "taka-lakh"
    if "মোট সংখ্যা" in src:
        return "lakh-crore"
    return "english-word"


def scored():
    results = []
    for src, expected in build_v2():
        k = category(src, expected)
        out = normalize(src)
        if expected is None:
            ok = not re.search(r"[0-9০-৯:A-Za-z]", out)
        else:
            ok = canon(out) == canon(expected)
        results.append((k, src, expected, out, ok))
    return results


def test_v2_accuracy():
    res = scored()
    total = collections.Counter(r[0] for r in res)
    passed = collections.Counter(r[0] for r in res if r[4])
    n, p = len(res), sum(passed.values())
    assert n == 1000
    assert p / n >= 0.95, {k: f"{passed[k]}/{total[k]}" for k in total}
