import os, subprocess as sp, sys
from math import ceil
from pathlib import Path
import numpy as np
from cenas.planos import draw

os.chdir(Path(__file__).parent)
from montagem import prepare

polido = "--polido" in sys.argv
voice, marks, original, real = prepare(polido)
frames = len(voice) // 800
name = "hora_do_silencio_p1"
out = Path("saida/polido" if polido else "saida/oficial")
out.mkdir(exist_ok=True, parents=True)
mix_file = out / "mix.wav"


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
    if polido:
        time = np.arange(len(mix)) / rate
        start = np.interp(67.6, original, real)
        bw = ceil(np.interp(72, original, real) * 60) / 60
        # Ruído grave sem tom definido para a ambiência de suspense.
        nodes = np.arange(0, len(voice) + 1200, 1200)
        rumble = np.interp(time * rate, nodes, rng.uniform(-1, 1, len(nodes)))
        fade = np.clip(time / 0.6, 0, 1) * np.clip((time[-1] - time) / 0.4, 0, 1)
        mix += rumble * fade * 0.012
        rain = rng.uniform(-1, 1, len(mix))
        rain = np.convolve(rain, [0.25, 0.5, 0.25], mode="same")
        mix += rain * fade * 0.014 * np.clip((time - start) / 0.55, 0, 1)
        sweep = np.clip((time - start) / 0.9, 0, 1) * np.exp(
            -np.maximum(0, time - start) / 1.1
        )
        mix += rain * sweep * 0.04
        hit_time = time - bw
        hit = (hit_time >= 0) & (hit_time < 0.20)
        u = hit_time[hit]
        mix[hit] += (
            0.31
            * np.exp(-32 * u)
            * (
                np.sin(2 * np.pi * (57 * u + 0.45 * (1 - np.exp(-48 * u))))
                + 0.28 * rain[hit] * np.exp(-65 * u)
            )
        )
    else:
        effect(72, 76, 17, 0.46, 0.61)
    effect(75.6, 41, 0.95, 0.09)
    rms = np.sqrt(np.mean(voice.reshape(-1, 800) ** 2, axis=1))
    env = np.convolve(np.minimum(rms / 0.035, 1), np.ones(9) / 9, mode="same")
    depth = 0.65 if polido else 0.29
    mix *= 1 - depth * np.interp(np.arange(len(mix)), np.arange(frames) * 800, env)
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
            str(mix_file),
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
        str(mix_file),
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
            surface = draw(
                float(np.interp(t, real, original)), marks, t, safe_zone=polido
            )
            proc.stdin.write(surface.get_data())
        proc.stdin.close()
        if proc.wait():
            raise SystemExit(1)
