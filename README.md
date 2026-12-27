# Kanthic

Kanthic (from কণ্ঠ, "voice") is an open source Bangla text-to-speech platform, planned as a self-hosted alternative to commercial voice services. It is built to run voices on an ordinary CPU server; a GPU is needed only to train new voices.

**Status:** Phase 0 (licence audit and data). There is no runnable platform yet.

## Planned features

- Natural Bangla text to speech with a Bangladeshi accent
- A Bangla text normalizer that reads numbers (lakh and crore), dates, time, Taka, phone numbers and English words correctly
- A web studio (Laravel + Inertia + Vue 3) and a REST API
- A CPU inference service (Python FastAPI, ONNX Runtime, VITS voices) in Docker
- Voice cloning later, only with recorded consent of the voice owner, and off by default when self-hosted

## Documents

- [Analysis and build plan](docs/plan.md): models, datasets, licences, architecture, safeguards and roadmap
- [Phase 0 report](docs/phase0-report.md): licence audit and data list
- [Dataset measurement tool](tools/phase0/README.md)

## Roadmap

| Phase | Goal |
| --- | --- |
| 0 | Licence audit and data |
| 1 | Baseline CPU voice |
| 2 | Bangla normalizer v1 |
| 3 | Web panel and REST API |
| 4 | Bangladeshi voices |
| 5 | Long-form studio |
| 6 | Voice cloning with consent |
| 7 | Open source release and cloud beta |

## Licence

Code: [GNU AGPL-3.0](LICENSE). Voice models trained on OpenSLR 37 data will be released under CC BY-SA 4.0. Third-party models and datasets keep their own licences; see the Phase 0 report.
