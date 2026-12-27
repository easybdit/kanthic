# Phase 2 report: Bangla normalizer v1

December 2026. Status: v1 built on branch `phase2-normalizer`; the 95% gate is open.

## What it does

`services/inference/normalizer.py` turns text into spoken Bangla before synthesis:

- numbers, lakh and crore (MIT package `bangla-normalizer`)
- dates, times, Taka, percent, temperature, phone numbers (digit by digit), ordinals
- dotted times such as 4.30 (read as a time, not a decimal)
- leftover digits after a month name, such as 15 December
- common English words (months, weekdays, Dhaka, Bangladesh, and about 20 more)

The service exposes it as `POST /v1/normalize`. `POST /v1/tts` applies it by default (`"normalize": false` turns it off).

## Tests

- 13 hand-checked cases in `tests/test_normalizer.py`: all pass.
- A generated set of 999 cases (`tests/normalizer_set.py`): 0-99 counts, taka, percent, ordinals, 200 Bangladeshi phone numbers, and 300 day-month sentences. Scored in `tests/test_normalizer_set.py`: **999/999** with four valid spelling variants accepted (উ/ঊ, আটাশ/আঠাশ, বাহান্ন/বায়ান্ন, তিপ্পান্ন/তেপ্পান্ন). Without the variants it is 989/999; all 10 misses were those spellings.
- **This does not pass the plan's gate.** The gate's 1,000 sentences should cover the hard cases (lakh/crore, times, English, emails), and the references should be checked by a person. The generated set has the expected readings written by hand in a number table, not checked by a listener, and it leaves out lakh/crore, times and English.

## Second generated set (harder cases)

`tests/normalizer_set_v2.py`: 1,000 cases. Lakh and crore numbers (with and without Indian commas, 500), Taka with lakh/crore (200), English dictionary words in sentences (200), times (150, loose check), English month names with a day (150). Scored in `tests/test_normalizer_set_v2.py`: **1000/1000**.

This set found one real bug: Indian-grouped numbers such as `57,65,75,024` were read as a list (`সাতান্ন,পঁয়ষট্টি,...`). Fixed by dropping the commas in digit groups before the library runs.

Limits of both generated sets: the expected readings are hand-written from a number table, not checked by a listener. The English set uses 13 dictionary words, so it checks matching in context, not coverage. Times pass if no digits or Latin letters remain.

## Known gaps

- Email addresses are read as written (`abc@x.com`); no test covers them.
- English words outside the 13-word dictionary are left in Latin letters.
- Time with বাজে reads as "সকাল আট টা ত্রিশ মিনিটে বাজে", which is correct but wordy.
- Spacing after a word like ঢাকা (ঢাকা তে, should be ঢাকাতে) is not fixed.
