"""Second generated set for the Bangla normalizer: the harder categories.

Adds lakh and crore numbers, Taka with lakh/crore, English words from the
normalizer's dictionary, times, and English month names. Expected readings
are written by hand from the number table in normalizer_set.py. English
expectations come from the dictionary, so this set checks matching in
context, not the dictionary itself. Times are checked loosely (no digits or
Latin letters may remain), since Bangla allows several time phrasings.
"""

import random

from normalizer_set import MONTHS, word
from normalizer import ENGLISH

MONTH_AND_DAY = {"january", "february", "march", "april", "may", "june", "july", "august",
                 "september", "october", "november", "december", "monday", "tuesday",
                 "wednesday", "thursday", "friday", "saturday", "sunday"}
EN_MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August",
             "September", "October", "November", "December"]


def indian_format(n: int) -> str:
    s = str(n)
    if len(s) <= 3:
        return s
    head, tail = s[:-3], s[-3:]
    groups = []
    while len(head) > 2:
        groups.insert(0, head[-2:])
        head = head[:-2]
    if head:
        groups.insert(0, head)
    return ",".join(groups + [tail])


def indian_words(crore: int, lakh: int, thousand: int, rest: int) -> str:
    parts = []
    if crore:
        parts.append(f"{word(crore)} কোটি")
    if lakh:
        parts.append(f"{word(lakh)} লাখ")
    if thousand:
        parts.append(f"{word(thousand)} হাজার")
    if rest:
        parts.append(word(rest))
    return " ".join(parts)


def build_v2(seed: int = 11):
    rnd = random.Random(seed)
    cases = []

    def big():
        crore = rnd.randint(0, 99)
        lakh = rnd.randint(0, 99)
        thousand = rnd.randint(0, 99)
        rest = rnd.randint(0, 99)
        if crore == lakh == thousand == rest == 0:
            rest = 1
        n = crore * 10**7 + lakh * 10**5 + thousand * 1000 + rest
        return n, indian_words(crore, lakh, thousand, rest)

    # 1. lakh and crore numbers in plain sentences (300)
    for i in range(300):
        n, words = big()
        src = str(n) if i % 2 == 0 else indian_format(n)
        cases.append((f"মোট সংখ্যা {src} জন।", f"মোট সংখ্যা {words} জন।"))

    # 2. Taka with lakh/crore (200)
    for i in range(200):
        n, words = big()
        src = str(n) if i % 2 == 0 else indian_format(n)
        cases.append((f"দাম {src} টাকা।", f"দাম {words} টাকা।"))

    # 3. English words from the dictionary, in sentences (200)
    templates = ["আমি {w} থেকে এসেছি।", "{w} নিয়ে কথা হলো।", "এটা {w} এর জন্য।", "আমার {w} ভালো লাগে।"]
    words = [(en, bn) for en, bn in ENGLISH.items() if en not in MONTH_AND_DAY]
    for i in range(200):
        en, bn = words[i % len(words)]
        t = templates[(i // len(words)) % len(templates)]
        cases.append((t.format(w=en.capitalize()), t.format(w=bn)))

    # 4. times, loose check (150)
    for i in range(150):
        h = rnd.randint(1, 12)
        m = rnd.choice(["00", "15", "30", "45"])
        src = f"{h}:{m}" if i % 2 == 0 else f"{h}.{m}"
        cases.append((f"সভা {src} টায়।", None))

    # 5. English month names with a day (150)
    for i in range(150):
        d = (i * 7) % 31 + 1
        mi = i % 12
        cases.append((f"{d} {EN_MONTHS[mi]} সভা হবে।", f"{word(d)} {MONTHS[mi]} সভা হবে।"))
    return cases


if __name__ == "__main__":
    for src, exp in build_v2():
        print(f"{src}\t{exp or ''}")
