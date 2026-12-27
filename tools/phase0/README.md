# Phase 0 tool: measure OpenSLR 37 bn-BD

Run this on a Linux server or in a Kaggle notebook with internet on. It reports hours,
speakers, sample rate and broken rows for the Bangladesh Bengali part of OpenSLR 37.

## On a Linux VPS

```bash
mkdir -p ~/bangla-voice/data && cd ~/bangla-voice/data
curl -LO https://www.openslr.org/resources/37/bn_bd.zip     # about 559 MiB, CC BY-SA 4.0
unzip -q bn_bd.zip -d bn_bd
python3 measure_dataset.py bn_bd | tee slr37_bn_bd_stats.txt
```

Copy `measure_dataset.py` next to the data first. It uses only the Python standard library.

## In a Kaggle notebook

Put `!` in front of each command above, or upload `measure_dataset.py` and run
`!python3 measure_dataset.py bn_bd`.

## What the output tells us

- Total hours and hours per speaker: whether one speaker has enough audio for a single voice
- Sample rate: VITS voices in the plan use 22.05 kHz, so audio is resampled if it is higher
- Rows missing audio: broken files to drop before training
