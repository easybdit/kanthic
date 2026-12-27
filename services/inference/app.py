"""Kanthic CPU inference service: Bangla VITS voices on ONNX Runtime.

Each voice is a folder under VOICE_DIR holding model.onnx and vocab.json.
"""

import io
import os
from pathlib import Path

import numpy as np
import onnxruntime as ort
import soundfile as sf
from fastapi import FastAPI, HTTPException
from fastapi.responses import Response
from pydantic import BaseModel, Field

from normalizer import normalize
from tokenizer import Tokenizer

SAMPLE_RATE = 22050
VOICE_DIR = Path(os.environ.get("VOICE_DIR", "voices"))
ORT_THREADS = int(os.environ.get("ORT_THREADS", "4"))
MAX_CHARS = int(os.environ.get("MAX_CHARS", "500"))


def load_voices() -> dict[str, tuple[ort.InferenceSession, Tokenizer]]:
    voices = {}
    if not VOICE_DIR.is_dir():
        return voices
    for folder in sorted(VOICE_DIR.iterdir()):
        model, vocab = folder / "model.onnx", folder / "vocab.json"
        if not (model.is_file() and vocab.is_file()):
            continue
        opts = ort.SessionOptions()
        opts.intra_op_num_threads = ORT_THREADS
        opts.inter_op_num_threads = 1
        session = ort.InferenceSession(str(model), opts, providers=["CPUExecutionProvider"])
        voices[folder.name] = (session, Tokenizer.from_file(vocab))
    return voices


VOICES = load_voices()
app = FastAPI(title="Kanthic inference", version="0.1.0")


class TTSRequest(BaseModel):
    text: str = Field(min_length=1, max_length=MAX_CHARS)
    voice: str = "male"
    normalize: bool = True


class NormalizeRequest(BaseModel):
    text: str = Field(min_length=1, max_length=MAX_CHARS)


@app.get("/healthz")
def healthz() -> dict:
    return {"ok": True, "voices": sorted(VOICES)}


@app.post("/v1/normalize")
def normalize_endpoint(req: NormalizeRequest) -> dict:
    return {"text": normalize(req.text)}


@app.post("/v1/tts")
def tts(req: TTSRequest) -> Response:
    if req.voice not in VOICES:
        raise HTTPException(404, f"unknown voice: {req.voice}")
    session, tokenizer = VOICES[req.voice]
    text = normalize(req.text) if req.normalize else req.text
    ids = tokenizer.encode(text)
    if not tokenizer.has_speech(ids):
        raise HTTPException(422, "no Bangla characters in text")
    x = np.array([ids], dtype=np.int64)
    x_len = np.array([len(ids)], dtype=np.int64)
    wav = session.run(["wav"], {"text": x, "text_lengths": x_len})[0].reshape(-1)
    buf = io.BytesIO()
    sf.write(buf, np.clip(wav, -1.0, 1.0), SAMPLE_RATE, format="WAV", subtype="PCM_16")
    return Response(content=buf.getvalue(), media_type="audio/wav")
