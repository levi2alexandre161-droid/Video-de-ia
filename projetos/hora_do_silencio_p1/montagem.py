"""Alinha o relógio original da animação às gravações, sem mudar a voz."""

import json
from pathlib import Path
import subprocess as sp
import numpy as np

PAUSAS = (
    ((1.23, 1.40), (5.87, 6.37)),
    ((2.68, 3.31), (8.82, 9.26)),
    ((2.79, 3.25), (3.85, 4.04), (4.74, 5.09), (8.03, 8.19), (9.25, 9.71)),
    ((1.06, 1.24), (2.13, 2.30), (4.51, 5.12), (8.06, 8.88)),
    ((2.89, 3.45), (4.99, 5.16), (7.71, 8.15)),
)
ENTRADAS = (0.08, 0.065, 0.055, 0.15, 0.06)
CAUDAS = (0.10, 0.07, 0.15, 0.07, 0.12)


def aparar(samples, bloco):
    rate = 48000
    cortes = [(0, round(ENTRADAS[bloco] * rate))]
    cortes.extend(
        (round((inicio + 0.06) * rate), round((fim - 0.06) * rate))
        for inicio, fim in PAUSAS[bloco]
    )
    cortes.append((len(samples) - round(CAUDAS[bloco] * rate), len(samples)))
    partes = [
        samples[fim:inicio].copy() for (_, fim), (inicio, _) in zip(cortes, cortes[1:])
    ]
    fade = np.linspace(0, 1, 240)
    for parte in partes:
        parte[:240] *= fade
        parte[-240:] *= fade[::-1]

    def remap(t):
        return (
            t
            - sum(max(0, min(t * rate, fim) - inicio) for inicio, fim in cortes) / rate
        )

    return np.concatenate(partes), remap


def prepare(polido=False):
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
        if polido:
            samples, remap = aparar(samples, i - 1)
        # Ganho constante em cada tomada antes da soma e do limitador.
        rms = np.sqrt(np.mean(samples**2))
        chunks.append(samples * (10 ** (-18 / 20) / rms))
        base = pos / 48000
        original.append(a)
        real.append(base)
        for line, (old, start, end) in zip(lines, offsets, strict=True):
            if polido:
                start, end = remap(start), remap(end)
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
