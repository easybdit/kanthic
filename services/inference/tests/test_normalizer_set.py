"""Scores the normalizer on the generated 1,000-case set (see normalizer_set.py).

Spelling variants that are both correct Bangla are treated as equal:
ঊ/উ, আঠাশ/আটাশ, বাহান্ন/বায়ান্ন, তিপ্পান্ন/তেপ্পান্ন.
"""

import collections
import unicodedata

from normalizer import normalize
from normalizer_set import build

VARIANTS = {"ঊ": "উ", "আঠাশ": "আটাশ", "বায়ান্ন": "বাহান্ন", "তেপ্পান্ন": "তিপ্পান্ন"}


def canon(s: str) -> str:
    s = unicodedata.normalize("NFC", s)
    for a, b in VARIANTS.items():
        s = s.replace(a, b)
    return s


def category(src: str) -> str:
    for key, name in [("ফোন", "phone"), ("টাকা", "taka"), ("পার্সেন্ট", "percent"),
                      ("নম্বর", "ordinal"), ("সভা", "date")]:
        if key in src:
            return name
    return "count"


def test_generated_set_accuracy():
    cases = build()
    total = collections.Counter()
    passed = collections.Counter()
    for src, expected in cases:
        k = category(src)
        total[k] += 1
        if canon(normalize(src)) == canon(expected):
            passed[k] += 1
    n, p = sum(total.values()), sum(passed.values())
    assert n == 1000
    assert p / n >= 0.98, {k: f"{passed[k]}/{total[k]}" for k in total}
