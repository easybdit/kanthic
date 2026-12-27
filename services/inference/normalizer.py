"""Bangla text normalizer v1: turns numbers, dates, time, money and English
words into Bangla words before synthesis.

Built on the MIT package bangla_normalizer (Md. Shohanur Rahman), with fixes
for cases it leaves unread: dotted times (4.30), leftover digits after a
month name (15 December), and common English words.
"""

import re

from bangla_normalizer import convert_number_to_words, normalize_text

BN_DIGITS = str.maketrans("০১২৩৪৫৬৭৮৯", "0123456789")

# Dotted time such as 4.30 টায় or ৪.৩০ বাজে: write it as 4:30 first.
DOTTED_TIME = re.compile(r"(?<![\d.])([0-9০-৯]{1,2})\.([0-9০-৯]{2})(?=\s*(?:টায়|টা|টার|বাজে|বাজ))")
DIGIT_RUN = re.compile(r"[0-9০-৯]+")
# Indian grouping written with commas (57,65,75,024 or 12,34,567): drop the
# commas first, or the library reads each group as a separate list item.
INDIAN_COMMAS = re.compile(r"(?<![0-9০-৯,])([0-9০-৯]{1,3}(?:,[0-9০-৯]{2,3})+)(?![0-9০-৯,])")
# The library adds its own period word (ভোর, সকাল, ...) to a time. When the
# sentence already names one, keep the sentence's word and drop the repeat.
PERIOD_TWICE = re.compile(
    r"(সকাল|দুপুর|বিকাল|বিকেল|সন্ধ্যা|রাত|ভোর)\s+(?:ভোর|সকাল|দুপুর|বিকাল|সন্ধ্যা|রাত)\s+"
)

ENGLISH = {
    "dhaka": "ঢাকা",
    "bangladesh": "বাংলাদেশ",
    "bangla": "বাংলা",
    "bengali": "বাংলা",
    "january": "জানুয়ারি", "february": "ফেব্রুয়ারি", "march": "মার্চ",
    "april": "এপ্রিল", "may": "মে", "june": "জুন", "july": "জুলাই",
    "august": "আগস্ট", "september": "সেপ্টেম্বর", "october": "অক্টোবর",
    "november": "নভেম্বর", "december": "ডিসেম্বর",
    "monday": "সোমবার", "tuesday": "মঙ্গলবার", "wednesday": "বুধবার",
    "thursday": "বৃহস্পতিবার", "friday": "শুক্রবার", "saturday": "শনিবার",
    "sunday": "রবিবার",
    "ok": "ওকে",
    "facebook": "ফেসবুক", "google": "গুগল", "youtube": "ইউটিউব",
    "whatsapp": "হোয়াটসঅ্যাপ", "internet": "ইন্টারনেট",
    "computer": "কম্পিউটার", "mobile": "মোবাইল", "phone": "ফোন",
}
ENGLISH_RE = re.compile(r"\b(" + "|".join(sorted(ENGLISH, key=len, reverse=True)) + r")\b", re.IGNORECASE)


def _english(text: str) -> str:
    return ENGLISH_RE.sub(lambda m: ENGLISH[m.group(1).lower()], text)


def _indian_commas(text: str) -> str:
    return INDIAN_COMMAS.sub(lambda m: m.group(1).replace(",", ""), text)


def _dotted_time(text: str) -> str:
    return DOTTED_TIME.sub(
        lambda m: f"{m.group(1).translate(BN_DIGITS)}:{m.group(2).translate(BN_DIGITS)}", text
    )


def _leftover_digits(text: str) -> str:
    return DIGIT_RUN.sub(
        lambda m: convert_number_to_words(m.group(0).translate(BN_DIGITS)), text
    )


def normalize(text: str) -> str:
    text = _indian_commas(text)
    text = _dotted_time(text)
    text = _english(text)
    text = normalize_text(text)
    text = PERIOD_TWICE.sub(lambda m: m.group(1) + " ", text)
    text = _leftover_digits(text)
    return re.sub(r"\s+", " ", text).strip()
