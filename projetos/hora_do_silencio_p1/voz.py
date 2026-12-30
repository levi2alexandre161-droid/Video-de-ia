"""Regenera voz.flac e marcas.json usando Edge ou um modelo local Faber."""

import json, sys, asyncio, subprocess as sp
from pathlib import Path
import numpy as np


def speak(text):
    if model:
        from piper_tts import SynthesisConfig

        config = SynthesisConfig(
            length_scale=1.58 if start in (32, 52) else 1.4,
            noise_scale=0.48,
            noise_w_scale=0.5,
        )
        return (
            np.concatenate(
                [c.audio_float_array for c in model.synthesize(text, config)]
            ),
            model.config.sample_rate,
        )
    import edge_tts

    asyncio.run(
        edge_tts.Communicate(text, "pt-BR-AntonioNeural", rate="-14%").save(
            "saida/bloco.mp3"
        )
    )
    return (
        np.frombuffer(
            sp.check_output(
                [
                    "ffmpeg",
                    "-v",
                    "error",
                    "-i",
                    "saida/bloco.mp3",
                    "-ar",
                    "24000",
                    "-f",
                    "f32le",
                    "-",
                ]
            ),
            "<f4",
        ),
        24000,
    )


def convert(a, sr, speed):
    return np.frombuffer(
        sp.check_output(
            [
                "ffmpeg",
                "-v",
                "error",
                "-f",
                "f32le",
                "-ar",
                str(sr),
                "-i",
                "-",
                "-af",
                f"atempo={speed}",
                "-ar",
                "24000",
                "-f",
                "f32le",
                "-",
            ],
            input=a.astype("<f4").tobytes(),
        ),
        "<f4",
    )


model = None
Path("saida").mkdir(exist_ok=True)
if len(sys.argv) > 1:
    from piper_tts import PiperVoice

    model = PiperVoice.load(sys.argv[1])
track = np.zeros(85 * 24000, "<f4")
marks = []
for start, end, lines in json.loads(Path("roteiro.json").read_text()):
    blocks = []
    for line in lines:
        text = (
            line.replace("24", "vinte e quatro")
            .replace("18", "dezoito")
            .replace(" 2.", " dois.")
            .replace(" —", ".")
        )
        a, sr = speak(text)
        nz = np.flatnonzero(abs(a) > 0.003)
        blocks.append(a[max(0, nz[0] - int(sr * 0.06)) : nz[-1] + int(sr * 0.1)])
    raw = sum(map(len, blocks)) / sr
    speed = max(
        0.64, raw / (end - start - (0.67 if start in (32, 52) else 0.36) * len(lines))
    )
    audio = [convert(a, sr, speed) for a in blocks]
    gap = ((end - start) * 24000 - sum(map(len, audio))) / (len(lines))
    assert gap > 2000
    pos = start * 24000 + int(gap * 0.42)
    print(start, raw, speed, gap / 24000, flush=True)
    for line, a in zip(lines, audio):
        track[pos : pos + len(a)] = a * 0.88 / max(abs(a))
        marks.append([pos / 24000, (pos + len(a)) / 24000, line])
        pos += len(a) + round(gap)
sp.run(
    [
        "ffmpeg",
        "-v",
        "error",
        "-y",
        "-f",
        "f32le",
        "-ar",
        "24000",
        "-i",
        "-",
        "-af",
        "loudnorm=I=-17:TP=-2:LRA=6",
        "-ar",
        "24000",
        "-sample_fmt",
        "s16",
        "voz.flac",
    ],
    input=track.tobytes(),
    check=True,
)
Path("marcas.json").write_text(json.dumps(marks, ensure_ascii=False, indent=2))
