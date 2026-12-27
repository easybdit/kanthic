"""Builds a generated test set for the Bangla normalizer.

Each case is (input, expected). Expected readings come from the number table
below, written by hand, not from the normalizer under test. Run:
    python3 normalizer_set.py > set.tsv
Covers 0-99 counts, taka, percent, ordinals, phone digits, and day-month
dates. It does NOT cover lakh/crore, times, emails or English words, which
need a human-checked set.
"""

import random

WORDS = (
    "শূন্য এক দুই তিন চার পাঁচ ছয় সাত আট নয় দশ এগারো বারো তেরো চৌদ্দ পনেরো ষোল "
    "সতেরো আঠারো উনিশ বিশ একুশ বাইশ তেইশ চব্বিশ পঁচিশ ছাব্বিশ সাতাশ আঠাশ উনত্রিশ ত্রিশ "
    "একত্রিশ বত্রিশ তেত্রিশ চৌত্রিশ পঁয়ত্রিশ ছত্রিশ সাঁইত্রিশ আটত্রিশ উনচল্লিশ চল্লিশ "
    "একচল্লিশ বিয়াল্লিশ তেতাল্লিশ চুয়াল্লিশ পঁয়তাল্লিশ ছেচল্লিশ সাতচল্লিশ আটচল্লিশ "
    "উনপঞ্চাশ পঞ্চাশ একান্ন বাহান্ন তিপ্পান্ন চুয়ান্ন পঞ্চান্ন ছাপ্পান্ন সাতান্ন আটান্ন "
    "উনষাট ষাট একষট্টি বাষট্টি তেষট্টি চৌষট্টি পঁয়ষট্টি ছেষট্টি সাতষট্টি আটষট্টি উনসত্তর "
    "সত্তর একাত্তর বাহাত্তর তিয়াত্তর চুয়াত্তর পঁচাত্তর ছিয়াত্তর সাতাত্তর আটাত্তর উনআশি "
    "আশি একাশি বিরাশি তিরাশি চুরাশি পঁচাশি ছিয়াশি সাতাশি আটাশি উননব্বই নব্বই "
    "একানব্বই বিরানব্বই তিরানব্বই চুরানব্বই পঁচানব্বই ছিয়ানব্বই সাতানব্বই আটানব্বই নিরানব্বই"
).split()

DIG = "শূন্য এক দুই তিন চার পাঁচ ছয় সাত আট নয়".split()
BN = str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯")
MONTHS = ["জানুয়ারি", "ফেব্রুয়ারি", "মার্চ", "এপ্রিল", "মে", "জুন", "জুলাই", "আগস্ট",
          "সেপ্টেম্বর", "অক্টোবর", "নভেম্বর", "ডিসেম্বর"]


def word(n: int) -> str:
    assert 0 <= n < 100 and len(WORDS) == 100
    return WORDS[n]


def build(seed: int = 7):
    rnd = random.Random(seed)
    cases = []
    for n in range(100):
        cases.append((f"আমার কাছে {n} জন লোক আছে।", f"আমার কাছে {word(n)} জন লোক আছে।"))
    for n in range(100):
        cases.append((f"আমার কাছে {n} জন লোক আছে।".translate(BN),
                      f"আমার কাছে {word(n)} জন লোক আছে।"))
    for n in range(100):
        cases.append((f"দাম {n} টাকা।", f"দাম {word(n)} টাকা।"))
    for n in range(100):
        cases.append((f"{n}% ছাড়।", f"{word(n)} পার্সেন্ট ছাড়।"))
    for n in range(1, 100):
        cases.append((f"{n} নম্বর বাস", f"{word(n)} নম্বর বাস"))
    for _ in range(200):
        # Bangladesh mobile numbers: 01 then an operator digit 3-9
        digits = "01" + str(rnd.randint(3, 9)) + "".join(str(rnd.randint(0, 9)) for _ in range(8))
        cases.append((f"ফোন {digits} এ কল করুন।",
                      "ফোন " + " ".join(DIG[int(d)] for d in digits) + " এ কল করুন।"))
    for i in range(300):
        month = MONTHS[i % 12]
        day = (i // 12) % 31 + 1
        cases.append((f"{day} {month} সভা হবে।", f"{word(day)} {month} সভা হবে।"))
    cases.append(("১০০ টাকা", "একশো টাকা"))  # one hundred, the 1,000th case
    return cases


if __name__ == "__main__":
    for src, exp in build():
        print(f"{src}\t{exp}")
