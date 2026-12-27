# Phase 0 report

December 2026.

No licence found in Phase 0 blocks an open, hosted release of the v1 plan. One check is still open (LIMMITS, behind IndicF5). The dataset measurement runs with tools/phase0/measure_dataset.py.

## Licence audit

| Item | Licence or terms found | Status | What it means |
| --- | --- | --- | --- |
| bangla\_tts male and female voices | MIT label; no LICENSE file and no IIT Madras credit in the repo; each checkpoint is a 998 MB .pth | Clear with notice | Ship the MIT text and the IIT Madras notice with any voice built from them |
| IIT Madras Indic TTS data | Royalty-free licence for a company or an individual; derived work may be distributed | Clear with notice | Keep its copyright notice (below) |
| OpenSLR 37 | CC BY-SA 4.0 | Clear | Voices trained on it are released under CC BY-SA 4.0 |
| Rasa (IndicF5 training data) | [CC BY 4.0](https://github.com/AI4Bharat/Rasa), includes Bengali | Clear | Fine for IndicF5 |
| IndicVoices-R | [CC BY 4.0](https://huggingface.co/datasets/ai4bharat/indicvoices_r); gated, needs a Hugging Face login and accepted conditions | Your step | Only if Phase 4 uses it |
| LIMMITS (IndicF5 training data) | [Challenge page](https://sites.google.com/view/limmits24/dataset/tts-training-data) names no terms; the data site isn’t readable from here | Open | Check before hosting IndicF5 cloning publicly in Phase 6 |
| Common Voice Bengali | CC0; downloads now go through [Mozilla Data Collective](https://github.com/common-voice/cv-dataset) | Your step | Only if Phase 4 uses it |
| Indic Parler-TTS | Apache-2.0; gated | Your step | Only if the “describe a voice” option goes ahead |

The IIT Madras notice to ship, from [its licence](https://www.iitm.ac.in/donlab/indictts/downloads/license.pdf): “COPYRIGHT 2016 TTS Consortium, TDIL, Meity represented by Hema A Murthy & S Umesh, DEPARTMENT OF Computer Science and Engineering and Electrical Engineering, IIT Madras. ALL RIGHTS RESERVED”.

## Data for the first voices

- **Core:** OpenSLR 37 bn-BD (about 559 MiB) and your own recordings of 2 to 4 Bangladeshi voice talents.
- **Optional, Phase 4:** IndicVoices-R Bengali, filtered Common Voice Bengali, IIT Madras data for pretraining only, since its accent is Indian Bengali.
- **Measurement:** tools/phase0/measure\_dataset.py reports hours, speakers, sample rate and broken rows. Run on logserver2, 27 December 2026, for bn-BD: 1,891 clips, 2.94 hours, 6 speakers (largest about 47 minutes), 48 kHz mono, no missing audio. Plan for 22.05 kHz resampling and for more hours from recordings.

## Licence

AGPL-3.0 for all code. Voice weights trained on OpenSLR 37 are released under CC BY-SA 4.0.
