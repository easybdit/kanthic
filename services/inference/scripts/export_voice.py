#!/usr/bin/env python3
"""Export a Coqui VITS checkpoint to ONNX plus vocab.json (run once per voice).

Needs the training stack, not the runtime service:
    pip install "coqui-tts[codec]" torch torchaudio onnx onnxruntime

Usage:
    python3 export_voice.py <checkpoint_dir> <out_dir>
    # checkpoint_dir holds config.json and pytorch_model.pth
    # writes out_dir/model.onnx and out_dir/vocab.json
"""

import json
import sys
from pathlib import Path

import torch
from TTS.tts.configs.vits_config import VitsConfig
from TTS.tts.models.vits import Vits


class Wrap(torch.nn.Module):
    """Inference path only: text ids in, waveform out."""

    def __init__(self, model):
        super().__init__()
        self.model = model

    def forward(self, x, x_lengths):
        out = self.model.inference(
            x,
            aux_input={"x_lengths": x_lengths, "d_vectors": None, "speaker_ids": None,
                       "language_ids": None, "durations": None},
        )
        return out["model_outputs"]


def main() -> None:
    ckpt, out_dir = Path(sys.argv[1]), Path(sys.argv[2])
    out_dir.mkdir(parents=True, exist_ok=True)

    cfg = VitsConfig()
    cfg.load_json(str(ckpt / "config.json"))
    model = Vits.init_from_config(cfg)
    model.load_checkpoint(cfg, str(ckpt / "pytorch_model.pth"), eval=True)
    model.eval()

    char_to_id = model.tokenizer.characters._char_to_id
    vocab = {ch: i for ch, i in char_to_id.items() if len(ch) == 1}
    blank_id = char_to_id[cfg.characters.blank]
    (out_dir / "vocab.json").write_text(
        json.dumps({"blank_id": blank_id, "add_blank": bool(cfg.add_blank), "vocab": vocab},
                   ensure_ascii=False, indent=1),
        encoding="utf-8",
    )

    wrap = Wrap(model).eval()
    ids = model.tokenizer.text_to_ids("আমি বাংলায় কথা বলতে পারি।")
    x = torch.LongTensor([ids])
    x_len = torch.LongTensor([len(ids)])
    torch.onnx.export(
        wrap, (x, x_len), str(out_dir / "model.onnx"),
        input_names=["text", "text_lengths"], output_names=["wav"],
        dynamic_axes={"text": {1: "T"}, "wav": {2: "S"}},
        opset_version=17, dynamo=False,
    )
    print("exported", out_dir)


if __name__ == "__main__":
    main()
