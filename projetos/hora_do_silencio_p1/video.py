import json, os, subprocess as sp
from pathlib import Path
import numpy as np
from cenas.planos import draw

os.chdir(Path(__file__).parent)
from montagem import prepare

voice, marks, original, real = prepare()
frames = len(voice) // 800
name = "hora_do_silencio_p1"
out = Path("saida/oficial")
out.mkdir(exist_ok=True, parents=True)


def sound():
    rate = 48000
    mix = np.zeros_like(voice)
    rng = np.random.default_rng(18)

    def effect(at, hz, decay, level, noise=0):
        start = round(rate * np.interp(at, original, real))
        a = mix[start : start + rate * 3]
        u = np.arange(len(a)) / rate
        a += (
            level
            * np.exp(-decay * u)
            * (
                np.sin(6.283 * (hz * u + 1 - np.exp(-38 * u)))
                + noise * rng.standard_normal(len(u)) * np.exp(-24 * u)
            )
        )

    for t in range(15, 83):
        effect(t, 920, 70, 0.026, 0.4)
    for t in (2, 19.2, 26.2, 36, 45.4, 52, 61, 67.6, 78.6, 80.4):
        effect(t, 55, 5, 0.17, 0.23)
    for t in (41, 43.25, 45.6, 48, 54, 59.1, 59.4):
        effect(t, 327, 19, 0.068, 1)
    for t in np.arange(61, 72, 0.69):
        effect(t, 64, 18, 0.105)
        effect(t + 0.16, 51, 22, 0.074)
    effect(72, 76, 17, 0.46, 0.61)
    effect(75.6, 41, 0.95, 0.09)
    # Atenuação de até 3 dB, suavizada em torno de cada sílaba.
    rms = np.sqrt(np.mean(voice.reshape(-1, 800) ** 2, axis=1))
    env = np.convolve(np.minimum(rms / 0.035, 1), np.ones(9) / 9, mode="same")
    mix *= 1 - 0.29 * np.interp(np.arange(len(mix)), np.arange(frames) * 800, env)
    mix += voice
    sp.run(
        [
            "ffmpeg",
            "-y",
            "-v",
            "error",
            "-f",
            "f32le",
            "-ar",
            str(rate),
            "-i",
            "-",
            "-af",
            "alimiter=limit=0.94:latency=1,volume=-3dB",
            "-ar",
            "48000",
            "saida/oficial/mix.wav",
        ],
        input=mix.tobytes(),
        check=True,
    )


if __name__ == "__main__":
    sound()
    cmd = [
        "ffmpeg",
        "-v",
        "error",
        "-y",
        "-f",
        "rawvideo",
        "-pixel_format",
        "bgr0",
        "-video_size",
        "1080x1920",
        "-framerate",
        "60",
        "-i",
        "-",
        "-i",
        "saida/oficial/mix.wav",
        "-c:v",
        "libx264",
        "-preset",
        "veryfast",
        "-threads",
        "4",
        "-crf",
        "18",
        "-pix_fmt",
        "yuv420p",
        "-c:a",
        "aac",
        "-b:a",
        "160k",
        "-movflags",
        "+faststart",
        str(out / (name + ".mp4")),
    ]
    with sp.Popen(cmd, stdin=sp.PIPE) as proc:
        for frame in range(frames):
            if frame % 600 == 0:
                print(frame, flush=True)
            t = frame / 60
            surface = draw(float(np.interp(t, real, original)), marks, t)
            proc.stdin.write(surface.get_data())
        proc.stdin.close()
        if proc.wait():
            raise SystemExit(1)
