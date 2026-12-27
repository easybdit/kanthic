# Inference service (Phase 1)

CPU text-to-speech for the Bangla VITS voices, on ONNX Runtime, behind FastAPI.

## API

- `GET /healthz`: status and the voices loaded
- `POST /v1/tts` with `{"text": "...", "voice": "male"}` returns `audio/wav` (22,050 Hz, 16-bit mono). Limit: 500 characters.
  - 404 unknown voice; 422 when the text has no Bangla letters.

## Voices

Each voice is a folder in `VOICE_DIR` (default `voices/`) with `model.onnx` and `vocab.json`.

Voices come from the MIT checkpoints `bangla-speech-processing/bangla_tts_male` and `bangla_tts_female` on Hugging Face. Convert them once with the training stack:

```bash
pip install "coqui-tts[codec]" torch torchaudio onnx onnxruntime
python3 scripts/export_voice.py <checkpoint_dir> voices/male
```

Keep the IIT Madras notice from [docs/phase0-report.md](../../docs/phase0-report.md) with any voice built from them.

## Run

```bash
pip install -r requirements.txt
VOICE_DIR=voices uvicorn app:app --port 8000
python3 -m pytest tests   # needs pytest and httpx
```

Docker: `docker build -t kanthic-inference .` then mount the voices at `/voices`.

## Known limits (Phase 1)

- The voices know only Bangla letters, vowel signs, digits and some punctuation. English letters and Latin digits are dropped silently. The Phase 2 normalizer must turn numbers and English into Bangla first.
- No text cleaning yet; the text is passed as written.
