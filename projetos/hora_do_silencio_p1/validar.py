"""Verifica o arquivo exportado e o alinhamento do roteiro."""

import json
from pathlib import Path
import subprocess as sp
import sys
import numpy as np

from montagem import prepare

polido = "--polido" in sys.argv
voice, marks, original, real = prepare(polido)
frames = len(voice) // 800
cut = float(np.interp(72, original, real))
version = "polido" if polido else "oficial"
file = f"saida/{version}/hora_do_silencio_p1.mp4"
data = json.loads(
    sp.check_output(["ffprobe", "-v", "error", "-show_streams", "-of", "json", file])
)
v, a = data["streams"]
assert (v["width"], v["height"], v["r_frame_rate"], int(v["nb_frames"])) == (
    1080,
    1920,
    "60/1",
    frames,
)
assert a["codec_name"] == "aac" and abs(float(a["duration"]) - frames / 60) < 0.05
lines = json.loads(Path("roteiro.json").read_text())
for start, end, phrases in lines:
    start, end = np.interp([start, end], original, real)
    assert [txt for s, e, txt in marks if start <= s < e <= end] == phrases
for s, e, txt in marks:
    assert np.max(abs(voice[int(s * 48000) : int(e * 48000)])) > 0.01, txt
for time in (cut - 0.2, cut + 0.2, frames / 60 - 1):
    pic = np.frombuffer(
        sp.check_output(
            [
                "ffmpeg",
                "-v",
                "error",
                "-ss",
                str(time),
                "-i",
                file,
                "-frames:v",
                "1",
                "-pix_fmt",
                "rgb24",
                "-f",
                "rawvideo",
                "-",
            ]
        ),
        np.uint8,
    ).reshape(-1, 3)
    assert (np.ptp(pic, axis=1).mean() < 3) == (time >= cut)
sp.run(["ffmpeg", "-v", "error", "-xerror", "-i", file, "-f", "null", "-"], check=True)
print(f"{frames} quadros · {frames/60:.3f} s · 60 fps · 1080×1920 · P&B {cut:.3f} s")
