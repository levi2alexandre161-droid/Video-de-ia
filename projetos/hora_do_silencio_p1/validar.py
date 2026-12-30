"""Verifica o arquivo exportado e o alinhamento do roteiro."""

import json
from pathlib import Path
import subprocess as sp
import numpy as np

file = "saida/hora_do_silencio_p1.mp4"
data = json.loads(
    sp.check_output(["ffprobe", "-v", "error", "-show_streams", "-of", "json", file])
)
v, a = data["streams"]
assert (v["width"], v["height"], v["r_frame_rate"], int(v["nb_frames"])) == (
    1080,
    1920,
    "60/1",
    5100,
)
assert a["codec_name"] == "aac" and abs(float(a["duration"]) - 85) < 0.05
marks = json.loads(Path("marcas.json").read_text())
lines = json.loads(Path("roteiro.json").read_text())
voice = np.frombuffer(
    sp.check_output(["ffmpeg", "-v", "error", "-i", "voz.flac", "-f", "f32le", "-"]),
    "<f4",
)
for start, end, phrases in lines:
    assert [txt for s, e, txt in marks if start <= s < e <= end] == phrases
for s, e, txt in marks:
    assert np.max(abs(voice[int(s * 24000) : int(e * 24000)])) > 0.04, txt
for time in (71.8, 72.2, 84):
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
    assert (np.ptp(pic, axis=1).mean() < 3) == (time >= 72)
sp.run(["ffmpeg", "-v", "error", "-xerror", "-i", file, "-f", "null", "-"], check=True)
print("5100 quadros · 85 segundos · 60 fps · 1080×1920 · áudio e corte P&B verificados")
