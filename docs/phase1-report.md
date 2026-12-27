# Phase 1 report: baseline CPU voices

December 2026. Status: engineering done on branch `phase1-baseline`; the listening gate is open.

## Voices

Both voices come from the MIT checkpoints `bangla-speech-processing/bangla_tts_male` and `bangla_tts_female` (Coqui VITS, 22,050 Hz). Their training data includes IIT Madras data, so keep the IIT Madras notice from [phase0-report.md](phase0-report.md) with any voice built from them.

## Service

`services/inference`: FastAPI on ONNX Runtime, tokenizer checked against Coqui on 303 sentences (0 mismatches). Unit tests pass (4). The Docker image builds and serves `/healthz` and `/v1/tts` with 4 CPUs.

## Gate 1: speed (1 minute of audio in under 30 s on 4 vCPU)

Measured on logserver2 (72 cores shared with other services, load about 10), pinned to cores 0-3. This is not a real 4 vCPU VPS, so repeat it on one.

| Model | Audio | Wall time | Per minute of audio |
|---|---|---|---|
| PyTorch, male | 66.3 s | 35.2 s | about 32 s |
| PyTorch, male (repeat) | 66.6 s | 31.8 s | about 29 s |
| PyTorch, female | 60.9 s | 26.7 s | about 26 s |
| ONNX, male | 65.7 s | 20.9 s | about 19 s |
| ONNX, female | 67.7 s | 20.0 s | about 18 s |

The ONNX path passes with margin; the PyTorch path is borderline. A 500-character request through the API took 9.5 to 11.4 s.

## Gate 2: listening (5 listeners, 10 sentences)

Open. The test set is 10 sentences for each voice (`sentences.txt`, `male_01`-`male_10`, `female_01`-`female_10`). Phase 1 closes when listeners report which voice and sentences are understood.

## Known limits

- The voices drop English letters and Latin digits silently. Phase 2 (normalizer) must convert numbers and English to Bangla first.
- No text cleaning yet; text is passed as written.
- Docker runs are not limited by the systemd slice; set `--cpus` and `--memory` on `docker run`.
