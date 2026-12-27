# Open source Bangla voice platform: analysis and build plan

Planning document, December 2026. Status: Phase 0.

## Summary and recommendation

Build a CPU-first Bangla TTS platform: VITS voices exported to ONNX for daily use, a Bangla text normalizer as the core asset, and a Laravel + Inertia + Vue 3 panel and REST API around a Python FastAPI inference service. A GPU is needed only to train voices and, later, for optional voice cloning, on free or hourly rented GPUs.

- **Day-1 voice:** the MIT-labelled Bangla VITS voices from Bangla Speech Processing run on CPU today and give a working baseline.
- **Own Bangladeshi voices:** fine-tune VITS on OpenSLR 37 bn-BD (CC BY-SA 4.0), Common Voice Bengali (CC0) and the project's own consented studio recordings.
- **Cloning, later:** IndicF5 (MIT, 0.4B parameters) clones a voice from a short clip, behind consent checks, on an optional GPU worker.
- **Keep out of a hosted or commercial release:** Meta MMS-TTS (CC BY-NC 4.0), XTTS and BnTTS (Coqui Public Model License, non-commercial), Indic-Speak (hosting it as a service needs the owner’s written approval) and the csebuetnlp normalizer (CC BY-NC-SA 4.0).
- **Licence:** AGPL-3.0 for the platform code; model weights under CC BY-SA 4.0 when they are trained on OpenSLR 37.

Eight gated phases reach a public cloud beta in about 5 to 6 months for one developer with a review gate after each phase. The platform is named Kanthic, from কণ্ঠ (voice).

## What ElevenLabs offers and what fits Bangla

Text to speech, a REST API and a small library of Bangladeshi voices are the parts worth building first; cloning comes later behind consent checks, and music, sound effects and voice agents stay out. ElevenLabs already sells Bengali TTS with five stock voices ([its Bengali page](https://elevenlabs.io/text-to-speech/bengali)), so the gap to fill is a Bangladeshi accent, correct reading of Taka, dates and lakh/crore numbers, and a free self-hosted option.

| ElevenLabs feature | What it does there | For the Bangla platform | Phase |
| --- | --- | --- | --- |
| Text to speech and Studio | Speech from text, long projects | Core product | 1, 3, 5 |
| Voice library | 17,000+ voices | 4 to 8 curated Bangladeshi voices, then contributed voices with consent | 4 |
| Voice cloning | Custom voice from samples | Consent-gated, off by default in self-hosted installs | 6 |
| API and SDKs | TTS, speech to text, dubbing and more | REST API from Laravel, plus SDKs for PHP/Laravel and JavaScript | 3 |
| Dubbing | Translates and re-voices video | Later option: also needs Bangla speech recognition and translation | 8 |
| Voice changer | Speech to speech | Later option | 8 |
| Sound effects, music, agents | Generative audio, voice agents | Out of scope | none |

## Models and toolkits, with licences checked at source

Three models are safe to build on for an open, hosted product (the Bangla Speech Processing VITS voices, IndicF5 and Indic Parler-TTS); four are not. A model’s licence label is not the whole story: the data it was trained on carries terms too, so each row names it.

| Model or toolkit | What it is | Licence at source | CPU | Use in the plan |
| --- | --- | --- | --- | --- |
| [bangla\_tts\_male / female](https://huggingface.co/bangla-speech-processing/bangla_tts_male) | Coqui VITS, 22.05 kHz, male and female | MIT; trained on IIT Madras data and Common Voice | Yes | Day-1 baseline voices (Phase 1) |
| [comprehensive-bangla-tts](https://github.com/mobassir94/comprehensive-bangla-tts) | Coqui VITS and GlowTTS recipes, phoneme VITS notebooks | MIT; IIT Madras data | Yes | Reference training code |
| [IndicF5](https://huggingface.co/ai4bharat/IndicF5) | Flow-matching TTS, 0.4B, clones from a reference clip and its transcript | MIT; gated download; terms allow cloning only with explicit permission | Slow, to be measured | Voice cloning engine (Phase 6) |
| [IndicF5\_Bangladeshi](https://huggingface.co/actorcritic/IndicF5_Bangladeshi) | Community fine-tune of IndicF5 | MIT; dataset not named | Slow | Listening test only until its data is known |
| [Indic Parler-TTS](https://huggingface.co/ai4bharat/indic-parler-tts) | 0.9B, voice set by a text description, 6 Bengali speakers | Apache-2.0; gated download | Possible, slow | Optional “describe a voice” feature |
| [MMS-TTS](https://huggingface.co/facebook/mms-tts) (ben) | Meta VITS, 1,000+ languages | CC BY-NC 4.0 | Yes | Research comparison only |
| XTTS v2 and [BnTTS](https://arxiv.org/pdf/2502.05729) | XTTS; BnTTS adds about 3,856 h of Bangla | [Coqui Public Model License](https://huggingface.co/coqui/XTTS-v1/raw/main/LICENSE): non-commercial; BnTTS names no weights or licence | No | Avoid |
| [Indic-Speak](https://huggingface.co/iniquitous/indic-speak-mlx-bf16) | 3B, built on Llama 3.2 | Indic Open Model License v1.0: hosting for others needs written approval; Llama licence too | No | Avoid |
| [coqui-ai-TTS (Idiap fork)](https://github.com/idiap/coqui-ai-TTS) | Maintained Coqui toolkit; VITS training, ONNX export for VITS | MPL-2.0 | Yes | Main training toolkit |
| [piper1-gpl](https://gitee.com/vhow/piper1-gpl) | Piper training and ONNX voices, embeds espeak-ng | GPL-3.0 | Yes | Alternative trainer; fine with an AGPL platform |

The baseline voices were trained on IIT Madras data, whose [licence](https://www.iitm.ac.in/donlab/indictts/downloads/license.pdf) is royalty-free and lets you distribute derived work, but requires keeping its copyright notice. Ship that notice with any voice built on it.

## Datasets

OpenSLR 37 bn-BD is the only open studio-style Bangladeshi TTS set found, so your own recordings of 2 to 4 consented voice talents are the real moat. Single-speaker VITS voices are commonly trained on several hours of clean speech each; plan 5 hours per voice as a floor and 10 as the target.

| Dataset | Size and content | Licence | Role |
| --- | --- | --- | --- |
| [OpenSLR 37](https://www.openslr.org/37) bn-BD | Google, multi-speaker, transcribed, about 559 MiB | CC BY-SA 4.0 | Main Bangladeshi accent data |
| OpenSLR 37 bn-IN | Indian Bengali, about 398 MiB | CC BY-SA 4.0 | Optional extra speakers |
| [Common Voice](https://en.wikipedia.org/wiki/Common_Voice) Bengali | Crowdsourced, [400+ hours](https://arxiv.org/abs/2206.14053v2), noisy phone audio | CC0 | Filtered for clean clips; also for speech-recognition checks |
| [IndicVoices-R](https://ai4bharat.iitm.ac.in/indicvoices_r) Bengali | 111.99 h, 617 speakers, collected in India | CC BY 4.0; gated | Multi-speaker pretraining |
| [IIT Madras Indic TTS](https://www.iitm.ac.in/donlab/indictts/database) | Studio male and female voices, by email request | Royalty-free custom licence; keep the copyright notice | High-quality pretraining |
| Your own recordings | 2 to 4 Bangladeshi voice talents, scripted news, stories, numbers | Yours; signed voice-use agreement | The product’s own voices |

OpenSLR 37’s ShareAlike clause is the main licence driver: release any weights trained on it under CC BY-SA 4.0. Voices trained only on CC0, CC BY and your own recordings can use a more open licence.

## CPU for daily use, GPU only for training

Every voice the platform serves by default is a VITS model exported to ONNX and run by ONNX Runtime on CPU, so a plain 4 vCPU VPS can run it with no GPU. The Idiap Coqui fork exports VITS to ONNX, and Piper voices are ONNX already.

- **Inference:** split text into sentences after normalization, synthesize each sentence, stream the first sentence back while the rest render, cache audio by a hash of text + voice + settings.
- **Speed target (Phase 1 gate):** 1 minute of audio in under 30 seconds on 4 vCPU. The figure is a target to measure, not a published benchmark.
- **Scaling:** add more inference containers behind the Laravel queue; CPU servers are cheaper and easier to find than GPU servers.
- **Training:** run on Kaggle’s free GPU quota or Colab for small fine-tunes, and rent a GPU by the hour for full training runs. Check each service’s current free quota and terms before Phase 4.
- **Cloning (Phase 6):** IndicF5 is a 0.4B model and its CPU speed is unmeasured. Test it on CPU first; if it is too slow, run cloning as a queued job on a GPU rented on demand.
- **Larger models:** Indic Parler-TTS (0.9B) is a premium, slower option on CPU, offered only if listeners clearly prefer it.

## Bangla text normalization

The normalizer decides whether a voice sounds Bangladeshi or broken, so it is a product of its own: a Python package used by the inference service and exposed as `/normalize` for preview in the panel. Two MIT packages, [pybangla](https://pypi.org/project/pybangla/3.0.5/) and [bangla-normalizer](https://pypi.org/project/bangla-normalizer/), already cover numbers, dates, Taka, time, phone numbers and ordinals; wrap or port their rules rather than start from zero. The [csebuetnlp normalizer](https://github.com/csebuetnlp/normalizer) is CC BY-NC-SA 4.0, so it stays out.

| Input | Spoken form | Rule |
| --- | --- | --- |
| ১২,৫০,০০০ টাকা | বারো লক্ষ পঞ্চাশ হাজার টাকা | Lakh and crore grouping |
| ৳৫০০ / Tk 500 / 500 BDT | পাঁচশো টাকা | Currency signs and codes |
| ১৬ ডিসেম্বর ১৯৭১ | ষোলো ডিসেম্বর উনিশশো একাত্তর | Dates and years |
| ১০:৩০ | সাড়ে দশটা | Time |
| ১ম, ২য় | প্রথম, দ্বিতীয় | Ordinals |
| ২৫% | পঁচিশ শতাংশ | Percent and units |
| ০১৭১১-xxxxxx | শূন্য এক সাত এক এক ... | Phone numbers, digit by digit |
| Facebook, AI | ফেসবুক, এ আই | English words: lexicon first, then letter-by-letter |
| ডা., মো. | ডাক্তার, মোহাম্মদ | Abbreviations |

Before these rules run, clean the script itself: Unicode normalization, broken conjuncts and stray hasanta, ZWJ and ZWNJ, য়/ড়/ঢ় written as two code points, khanda ta (ৎ), mixed Bangla and Latin digits, emoji, and punctuation turned into pauses. Build a test set of 1,000 real sentences from Bangladeshi news, notices and school material, and make “95% read correctly in a spot check” the Phase 2 gate.

## Architecture

Laravel owns users, billing and the API; a Python FastAPI service in Docker turns text into audio on CPU, and it is never exposed to the internet directly.

Components:

Web panel: Vue 3 + Inertia · Studio editor, voices, history, billing\
API clients · REST API and SDKs\
Laravel app and REST API · Auth, teams and API keys (Sanctum), rate limits per key · Projects, voice library, text editor, history · Usage metering in characters, plans and credits · Queue jobs for long text (Redis + Horizon), webhooks · Consent records and audit log for cloned voices\
MySQL or PostgreSQL\
Redis (queue, cache)\
Audio files (S3/MinIO)\
internal HTTP\
on demand\
Inference service: Python FastAPI in Docker (CPU) · /normalize: Bangla normalizer (numbers, dates, ৳, English words) · /synthesize: ONNX Runtime runs the VITS voices sentence by sentence · Audio out: WAV, MP3, OGG via ffmpeg, cached by text hash · /voices and /health for the panel and monitoring\
GPU worker (optional) · Rented by the hour · IndicF5 voice cloning · Model training jobs · Same API as the CPU service

Short requests (a few sentences) run straight through and stream back; long text becomes a queued job split by sentence, with a webhook or panel notice when the file is ready. Laravel calls the inference service over the internal Docker network with a shared secret, so the Python side stays small: normalizer, ONNX runner, audio encoder. The panel is Vue 3 with Inertia in strict JavaScript, and the same REST API serves outside apps, so SDKs and integrations stay thin.

## Voice cloning consent and misuse safeguards

Cloning ships last (Phase 6), off by default in self-hosted installs, and only for a voice whose owner has recorded their own consent. Cloned voices are the main way a tool like this gets used for scams and fake news, so these checks are part of the core, not an add-on.

- **Recorded consent:** the voice owner reads a consent sentence that names the platform, the date and the account; the clip is stored with the voice.
- **Speaker match:** compare the consent clip with the training samples using a speaker-verification model, and block the clone when they don’t match.
- **Public figures:** no cloning of politicians, celebrities or news presenters without a signed agreement; a manual review queue for flagged names.
- **Watermark:** add an inaudible watermark and metadata to every generated file; evaluate an open watermarking model in Phase 6 and check its licence first.
- **Limits and logs:** per-account rate limits, an audit log of who generated what, and an abuse report button with takedown of the voice.
- **Terms of use:** forbid impersonation, fraud and political deception; voice talents in the library sign a voice-use agreement that covers payment and withdrawal.
- **Legal check:** get advice on Bangladesh’s digital and privacy law before the cloud beta, since a hosted service holds voice recordings of real people.

IndicF5’s own terms already require explicit permission for every cloned voice, so these checks also keep the platform inside its model licence.

## Open source licence

AGPL-3.0 is the licence for all platform code: anyone may self-host it free, but a company that runs a modified copy as a service must publish its changes, which protects the project's own hosted service. It works with the GPL-3.0 Piper trainer and the MPL-2.0 Coqui toolkit.

| Licence option | Effect | Fit |
| --- | --- | --- |
| AGPL-3.0, all code | Free self-hosting; hosted forks must share changes | Chosen |
| AGPL-3.0 core + paid business modules | Open core | Option if team features sell |
| MIT or Apache-2.0 | Widest use; others can close their copies | Not suggested for a cloud business |
| Voice weights: CC BY-SA 4.0 | Required when trained on OpenSLR 37 | Default for released voices |
| Project studio voices: kept private | Talents may not agree to public release | Decide per voice talent |


## Roadmap with approval gates

A working Bangla voice on CPU comes at the end of Phase 1, about 3 to 4 weeks in; the public open source release and cloud beta come at the end of Phase 7.

| Phase | Weeks (rough) | Delivers | Gate |
| --- | --- | --- | --- |
| 0 Licence audit and data | 1 to 2 | Dataset list, licence audit, name and licence | Every dataset and model allows open release and hosting |
| 1 Baseline CPU voice | 2 | MIT Bangla VITS voices on ONNX Runtime behind FastAPI | 1 min of audio in under 30 s on 4 vCPU; 5 listeners understand 10 test sentences |
| 2 Bangla normalizer v1 | 2 to 3 | Lakh/crore, dates, time, Taka, phone, ordinals, English words; 1,000-sentence test set | 95% of test sentences read correctly |
| 3 Laravel panel and API | 3 | Auth, API keys, studio editor, history, queue, usage metering, webhooks | End-to-end demo from panel and REST |
| 4 Bangladeshi voices | 4 to 6 | 2 to 4 consented voice talents, VITS fine-tune, ONNX export | Listeners prefer new voices in a blind test |
| 5 Long-form studio | 2 to 3 | Pauses, speed, pronunciation dictionary, chapters, MP3 export | 30-minute chapter renders on CPU |
| 6 Voice cloning with consent | 4 to 6 | IndicF5 on optional GPU worker; consent, speaker match, watermark | Safeguards test passes; off by default when self-hosted |
| 7 Open source release and cloud beta | 2 | Docs, Docker Compose, model cards, hosted beta | Fresh install works from the README |
| 8 Later options | - | Dubbing, speech to speech, Android SDK | Own plan and gate each |

Recording voice talents (Phase 4) can start while the panel is built in Phase 3, which can save 2 to 3 weeks. Each phase ends with a review gate before the next one starts.

## Risks and open questions

The biggest risk is voice quality from limited open Bangladeshi data, which your own recordings fix; the second is licence drift in the data chain behind each model.

- **Data behind models:** IndicF5 was trained on Rasa, IndicTTS, LIMMITS and IndicVoices-R; Rasa is CC BY 4.0; the LIMMITS terms are still unconfirmed and must be checked before IndicF5 is used in a hosted service.
- **OpenSLR 37 details (measured 27 Dec 2026):** bn-BD is 1,891 clips, 2.94 hours, 6 speakers (largest about 47 minutes), 48 kHz mono, 97,171 characters of text, no missing audio. The zip is 559 MiB, not 3 hours of audio, so the data is small for one voice; resample to 22.05 kHz for VITS, and plan Phase 4 recordings to add most of the hours.
- **CPU speed:** the Phase 1 target is unmeasured; if VITS on a 4 vCPU server misses it, smaller models or more cores are the fallback.
- **Accent:** IndicVoices-R and IIT Madras data are Indian Bengali; too much of it can pull voices away from a Bangladeshi accent.
- **Gated downloads:** IndicF5, Indic Parler-TTS and IndicVoices-R ask you to accept terms on Hugging Face before download.

## Sources

Pages opened in December 2026; some were served from stored copies dated a few days earlier.

- [ElevenLabs Bengali text to speech](https://elevenlabs.io/text-to-speech/bengali)
- [bangla\_tts\_male model card](https://huggingface.co/bangla-speech-processing/bangla_tts_male)
- [comprehensive-bangla-tts](https://github.com/mobassir94/comprehensive-bangla-tts)
- [IndicF5](https://huggingface.co/ai4bharat/IndicF5) and [IndicF5\_Bangladeshi](https://huggingface.co/actorcritic/IndicF5_Bangladeshi)
- [Indic Parler-TTS](https://huggingface.co/ai4bharat/indic-parler-tts)
- [MMS-TTS](https://huggingface.co/facebook/mms-tts)
- [Coqui Public Model License (XTTS)](https://huggingface.co/coqui/XTTS-v1/raw/main/LICENSE)
- [BnTTS paper](https://arxiv.org/pdf/2502.05729)
- [Indic-Speak (community MLX copy, licence summary)](https://huggingface.co/iniquitous/indic-speak-mlx-bf16)
- [coqui-ai-TTS, Idiap fork](https://github.com/idiap/coqui-ai-TTS)
- [piper1-gpl mirror](https://gitee.com/vhow/piper1-gpl) and [piper1-gpl releases](https://github.com/OHF-Voice/piper1-gpl/releases)
- [OpenSLR 37](https://www.openslr.org/37)
- [IndicVoices-R](https://ai4bharat.iitm.ac.in/indicvoices_r)
- [IIT Madras Indic TTS database](https://www.iitm.ac.in/donlab/indictts/database) and [its licence](https://www.iitm.ac.in/donlab/indictts/downloads/license.pdf)
- [Common Voice](https://en.wikipedia.org/wiki/Common_Voice) and [Bengali Common Voice paper](https://arxiv.org/abs/2206.14053v2)
- [pybangla](https://pypi.org/project/pybangla/3.0.5/), [bangla-normalizer](https://pypi.org/project/bangla-normalizer/), [csebuetnlp normalizer](https://github.com/csebuetnlp/normalizer)
