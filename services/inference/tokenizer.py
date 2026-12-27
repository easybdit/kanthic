"""Character tokenizer for the Bangla VITS voices.

Matches Coqui TTS for these checkpoints: unknown characters are dropped, and
a blank token is placed before, between and after the characters (add_blank).
The vocabulary is exported from the checkpoint into vocab.json by
scripts/export_voice.py, so the runtime service does not need torch.
"""

import json
import unicodedata
from pathlib import Path


class Tokenizer:
    def __init__(self, vocab: dict[str, int], blank_id: int, add_blank: bool = True):
        self.vocab = vocab
        self.blank_id = blank_id
        self.add_blank = add_blank
        # Letters, vowel signs and digits count as speech; spaces and punctuation do not.
        self.speech_ids = {
            i for ch, i in vocab.items()
            if unicodedata.category(ch)[0] in "LMN"
        }

    @classmethod
    def from_file(cls, path: Path) -> "Tokenizer":
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        return cls(data["vocab"], data["blank_id"], data.get("add_blank", True))

    def encode(self, text: str) -> list[int]:
        ids: list[int] = []
        for ch in text:
            token = self.vocab.get(ch)
            if token is None:
                continue
            if self.add_blank:
                ids.append(self.blank_id)
            ids.append(token)
        if self.add_blank:
            ids.append(self.blank_id)
        return ids

    def has_speech(self, ids: list[int]) -> bool:
        return any(i in self.speech_ids for i in ids)
