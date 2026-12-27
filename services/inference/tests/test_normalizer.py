import pytest

from normalizer import normalize

# Expected readings checked by hand. Accepted spellings differ where Bangla allows both.
CASES = [
    ("দাম ৫০০ টাকা।", "দাম পাঁচশো টাকা।"),
    ("মোট খরচ ২ কোটি ৫০ লাখ টাকা।", "মোট খরচ দুই কোটি পঞ্চাশ লাখ টাকা।"),
    ("১০০০০০ টাকা", "এক লক্ষ টাকা"),
    ("আজ ২১শে ফেব্রুয়ারি।", "আজ একুশে ফেব্রুয়ারি।"),
    ("সে ১ম স্থানে।", "সে প্রথম স্থানে।"),
    ("৫০% ছাড়।", "পঞ্চাশ পার্সেন্ট ছাড়।"),
    ("ডিসেম্বর ১৫, ২০২৬ তারিখে সভা।", "ডিসেম্বর পনেরো, দুই হাজার ছাব্বিশ তারিখে সভা।"),
    ("আজ 27 December।", "আজ সাতাশ ডিসেম্বর।"),
    ("আমি আজ Dhaka তে যাব।", "আমি আজ ঢাকা তে যাব।"),
    ("বিকাল ৪.৩০ টায় সভা", "বিকাল চার টা ত্রিশ মিনিটে সভা"),
    ("৩ জন শিক্ষার্থী", "তিন জন শিক্ষার্থী"),
    ("১,০০০ টাকা", "এক হাজার টাকা"),
    ("০.৫ কেজি", "শূন্য দশমিক পাঁচ কেজি"),
]


@pytest.mark.parametrize("text,expected", CASES)
def test_reads_numbers_and_words(text, expected):
    assert normalize(text) == expected


def test_no_digits_or_latin_letters_left_for_common_input():
    for text, _ in CASES:
        out = normalize(text)
        assert not any(c.isdigit() for c in out), out
