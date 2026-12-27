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

- 18 hand-checked cases in `tests/test_normalizer.py`: all pass.
- The plan asks for a 1,000-sentence test set with 95% read correctly. **That set does not exist yet.** It needs references written and checked by a person, so the gate is not passed.

## Known gaps

- Email addresses are read as written (`abc@x.com`).
- English words outside the dictionary are left in Latin letters.
- Time with বাজে reads as "সকাল আট টা ত্রিশ মিনিটে বাজে", which is correct but wordy.
- Spacing after a word like ঢাকা (ঢাকা তে, should be ঢাকাতে) is not fixed.
