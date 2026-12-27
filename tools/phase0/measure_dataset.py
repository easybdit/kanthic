#!/usr/bin/env python3
"""Measure a TTS dataset in OpenSLR 37 layout (line_index.tsv + wav files).

Usage:
    python3 measure_dataset.py /path/to/bn_bd

Prints utterance count, total hours, sample rates, speaker count (guessed
from the file name prefix), duration spread, and rows whose wav is missing.
Uses only the Python standard library.
"""
import collections
import csv
import pathlib
import statistics
import sys
import wave


def find_files(root):
    tsv = next(root.rglob("line_index.tsv"), None)
    wavs = {p.stem: p for p in root.rglob("*.wav")}
    return tsv, wavs


def speaker_of(file_id):
    # OpenSLR crowdsourced sets name files <lang>_<speaker>_<utterance>.
    # Check the printed sample names to confirm this holds.
    parts = file_id.split("_")
    return "_".join(parts[:2]) if len(parts) >= 3 else parts[0]


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(1)
    root = pathlib.Path(sys.argv[1])
    tsv, wavs = find_files(root)
    if tsv is None:
        print("line_index.tsv not found under", root)
        sys.exit(1)

    rows = []
    with tsv.open(encoding="utf-8") as fh:
        for row in csv.reader(fh, delimiter="\t"):
            if len(row) >= 2:
                rows.append((row[0].strip(), row[-1].strip()))

    durations = []
    rates = collections.Counter()
    channels = collections.Counter()
    speakers = collections.Counter()
    seconds_by_speaker = collections.Counter()
    missing = []
    chars = 0

    for file_id, text in rows:
        path = wavs.get(file_id)
        if path is None:
            missing.append(file_id)
            continue
        with wave.open(str(path), "rb") as w:
            secs = w.getnframes() / float(w.getframerate())
            rates[w.getframerate()] += 1
            channels[w.getnchannels()] += 1
        spk = speaker_of(file_id)
        durations.append(secs)
        speakers[spk] += 1
        seconds_by_speaker[spk] += secs
        chars += len(text)

    total = sum(durations)
    print("Transcript rows:      ", len(rows))
    print("Wav files found:      ", len(wavs))
    print("Rows with audio:      ", len(durations))
    print("Rows missing audio:   ", len(missing))
    print("Total hours:           %.2f" % (total / 3600))
    if durations:
        print("Clip seconds min/median/max: %.1f / %.1f / %.1f" % (
            min(durations), statistics.median(durations), max(durations)))
    print("Sample rates:         ", dict(rates))
    print("Channels:             ", dict(channels))
    print("Characters of text:   ", chars)
    print("Speakers (guessed):   ", len(speakers))
    print("Sample file names:    ", [r[0] for r in rows[:3]])
    print()
    print("Top speakers by minutes:")
    for spk, secs in seconds_by_speaker.most_common(15):
        print("  %-20s %6.1f min  %5d clips" % (spk, secs / 60, speakers[spk]))
    if missing:
        print()
        print("First missing ids:", missing[:10])


if __name__ == "__main__":
    main()
