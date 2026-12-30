"""Alinha o relógio original da animação às gravações, sem mudar a voz."""

import json
from pathlib import Path
import subprocess as sp
import numpy as np


def prepare():
    script = json.loads(Path("roteiro.json").read_text())
    cues = json.loads(Path("tempos.json").read_text())
    chunks, marks = [], []
    original, real = [], []
    pos = 0
    for i, ((a, b, lines), offsets) in enumerate(zip(script, cues, strict=True), 1):
        raw = sp.check_output(
            [
                "ffmpeg",
                "-v",
                "error",
                "-xerror",
                "-i",
                f"audio/bloco{i}.mp3",
                "-ac",
                "1",
                "-ar",
                "48000",
                "-f",
                "f32le",
                "-",
            ]
        )
        samples = np.frombuffer(raw, "<f4")
        # Ganho constante em cada tomada antes da soma e do limitador.
        rms = np.sqrt(np.mean(samples**2))
        chunks.append(samples * (10 ** (-18 / 20) / rms))
        base = pos / 48000
        original.append(a)
        real.append(base)
        for line, (old, start, end) in zip(lines, offsets, strict=True):
            if old > a:
                original.append(old)
                real.append(base + start)
            marks.append((base + start, base + end, line))
        pos += len(samples)
    data = np.concatenate(chunks)
    data = np.pad(data, (0, (-len(data)) % 800))
    original.append(script[-1][1])
    real.append(len(data) / 48000)
    assert np.all(np.diff(real) > 0) and np.all(np.diff(original) > 0)
    return data, marks, original, real
