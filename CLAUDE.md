# Kanthic — guide for Claude Code

Kanthic is an open source Bangla (Bangladeshi accent) text-to-speech platform, an ElevenLabs-style alternative that runs on CPU. Licence: AGPL-3.0. Read `docs/plan.md` and the phase reports in `docs/` before any work.

## Working rules
- Work one phase at a time. At the end of each phase, stop, write a short report (what was built, how it was tested, what is left) and wait for my OK before starting the next phase.
- Never add Claude attribution to commits or PRs (no `Co-Authored-By: Claude`, no "Generated with Claude Code" lines). Commits are authored by me.
- Small, focused commits with clear messages. Open a PR per phase unless I say otherwise.
- Don't add a model, dataset or package without checking its licence. Allowed for release: MIT, Apache-2.0, BSD, MPL-2.0, GPL/AGPL, CC0, CC BY, CC BY-SA. Not allowed: anything non-commercial (CC BY-NC, Coqui Public Model License) or "no hosting" licences (MMS-TTS, XTTS/BnTTS, Indic-Speak, csebuetnlp normalizer).
- Keep the IIT Madras copyright notice with any voice derived from IIT Madras data.
- No secrets, API keys, .env files or private data in the repo.

## Stack
- Inference service: Python 3.11+, FastAPI, ONNX Runtime (CPU), in Docker. Internal only, called by Laravel with a shared secret.
- Voices: VITS exported to ONNX. Training uses the Idiap fork `coqui-tts`; GPU only for training, never required at runtime.
- Panel + API: Laravel + Inertia.js + Vue 3. Strict JavaScript only, no TypeScript. SCSS with `@use`, not `@import`. Eager-load Eloquent relationships.
- Queue long text as jobs split by sentence; cache audio by hash of text + voice + settings.

## Repo layout
- `services/inference/` FastAPI service, ONNX runner, tokenizer, Bangla normalizer (`normalizer.py`) and their tests
- `panel/` Laravel + Inertia + Vue app (Phase 3, not started)
- `training/` recipes and scripts, not needed at runtime (Phase 4, not created yet)
- `docs/` plan, phase reports
- `tools/` helper scripts

## Bangla normalization (core asset)
Numbers with lakh/crore, Taka (৳, Tk, BDT), dates and years, time (১০:৩০ → সাড়ে দশটা), ordinals, percent and units, phone numbers digit by digit, English words via lexicon then letters, abbreviations (ডা., মো.), plus Unicode cleanup (ZWJ/ZWNJ, য়/ড়/ঢ় forms, khanda ta, mixed digits). Every rule gets a test.

## Status (December 2026)
- Phase 0 done. Phase 1 and Phase 2 engineering merged to main.
- Open gates: Phase 1 listening test (5 listeners, 10 sentences per voice); Phase 2 human-checked 1,000-sentence set. Email addresses are not normalized yet.

## Phase gates
- Phase 1: baseline Bangla VITS voice on CPU behind FastAPI + Docker. Target: 1 minute of audio in under 30 s on 4 vCPU (measure on my VPS).
- Phase 2: normalizer reads 95% of a 1,000-sentence Bangladeshi test set correctly.
- Phase 3: Laravel panel + REST API, queue, cache, API keys.
- Later phases follow `docs/plan.md`. Voice cloning (Phase 6) only with recorded consent, speaker match and watermarking.

## Commands
Inference service (run in `services/inference`):
- `pip install -r requirements.txt`
- `VOICE_DIR=voices uvicorn app:app --port 8000`
- `python3 -m pytest tests` (needs pytest and httpx)
- `docker build -t kanthic-inference .`, mount voices at `/voices`, set `--cpus` and `--memory`

Add Laravel commands (php artisan test, npm run build) when Phase 3 starts.
