from pathlib import Path
import subprocess as sp
import json, os, zipfile
import numpy as np
from planos import quadro

os.chdir(Path(__file__).parent)
out = Path("saida")
out.mkdir(exist_ok=True)
rate = 48000
fps = 60
step = rate // fps
script = json.loads(Path("roteiro.json").read_text())
name = "hora_do_silencio_p2"
cover_frames = 45
# Trechos silenciosos medidos nos arquivos locais em segundos.
cuts = [
    [(5.04, 5.21), (7.59, 7.86), (8.98, 9.20)],
    [(4.22, 4.59), (5.21, 5.34), (7.06, 7.14), (7.83, 7.91), (9.65, 10.01)],
    [(2.98, 3.38), (7.83, 7.98), (8.64, 8.86), (12.76, 12.86)],
    [(8.66, 8.85), (12.79, 12.86)],
    [
        (0.75, 1.07),
        (2.64, 2.77),
        (4, 4.1),
        (6.31, 7.06),
        (10.4, 10.75),
        (11.54, 11.75),
        (13.15, 13.52),
        (15.73, 15.92),
    ],
]


def prepare():
    parts = [np.zeros(cover_frames * step, dtype="f4")]
    timing = []
    for i, regions in enumerate(cuts, 1):
        path = next(
            (
                p
                for p in (Path(f"audio/cena_{i:02d}.{ext}") for ext in ("mp3", "wav"))
                if p.is_file()
            ),
            None,
        )
        if not path:
            raise FileNotFoundError(f"Falta o áudio local da cena {i}")
        raw = sp.check_output(
            [
                "ffmpeg",
                "-v",
                "error",
                "-xerror",
                "-i",
                str(path),
                "-ar",
                str(rate),
                "-ac",
                "1",
                "-f",
                "f32le",
                "-",
            ]
        )
        a = np.frombuffer(raw, "<f4")
        keep = np.ones(len(a), bool)
        for x, y in regions:
            r = slice(round(x * rate), round(y * rate))
            if np.max(abs(a[r])) < 0.012:
                keep[r] = False
        mapping = np.cumsum(keep)
        chunk = a[keep]
        start = sum(map(len, parts))
        timing.append((start, mapping))
        parts.append(chunk * (0.114 / np.sqrt(np.mean(chunk**2))))
    return np.concatenate(parts), timing


def mix(speech, timing, speed, frames):
    rng = np.random.default_rng(120)
    size = frames * step
    if speed > 1:
        data = sp.check_output(
            [
                "ffmpeg",
                "-v",
                "error",
                "-f",
                "f32le",
                "-ar",
                "48000",
                "-i",
                "-",
                "-af",
                f"atempo={speed}",
                "-f",
                "f32le",
                "-",
            ],
            input=speech.astype("<f4").tobytes(),
        )
        speech = np.frombuffer(data, "<f4")
    speech = np.pad(speech[:size], (0, max(0, size - len(speech))))
    time = np.arange(size) / rate
    low = np.arange(0, size + 650, 650)
    bed = np.interp(np.arange(size), low, rng.normal(0, 0.011, len(low)))
    rain = np.convolve(rng.normal(0, 0.011, size), np.ones(4) / 4, "same")
    bed += rain * (1 + 0.24 * np.sin(time * 2))

    def fx(scene, at, freq, decay, level, crack):
        base, mapping = timing[scene - 1]
        pos = round((base + mapping[round(rate * at)]) / speed)
        target = bed[pos : pos + rate]
        t = np.arange(len(target)) / rate
        target += (
            level
            * np.exp(-decay * t)
            * (
                np.sin(6.283 * (freq * t + 0.7 * (1 - np.exp(-80 * t))))
                + crack * rng.uniform(-1, 1, len(t)) * np.exp(-100 * t)
            )
        )

    fx(1, 5.76, 485, 46, 0.24, 0.9)
    fx(1, 5.85, 231, 34, 0.14, 0.6)
    fx(2, 11.19, 64, 3, 0.053, 0.08)
    for tap in [5.58, 5.93]:
        fx(3, tap, 735, 52, 0.235, 0.54)
        fx(3, tap, 1680, 26, 0.065, 0.08)
    fx(4, 8.83, 60, 4, 0.065, 0.06)
    fx(5, 10.76, 66, 18, 0.49, 0.64)
    fx(5, 10.76, 1238, 15, 0.12, 0.25)
    start = timing[4][0] / rate / speed
    bed += (
        0.019 * np.sin(2 * np.pi * 179 * time) * np.exp(-0.4 * (time - start - 2) ** 2)
    )
    env = np.sqrt(np.mean(speech.reshape(-1, step) ** 2, axis=1))
    duck = np.convolve(np.clip(env / 0.033, 0, 1), np.ones(9) / 9, "same")
    bed *= 1 - 0.62 * np.interp(np.arange(size), np.arange(frames) * step, duck)
    bed *= np.clip((time[-1] - time) / 0.25, 0, 1)
    result = out / f"mix_{frames}.wav"
    sp.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-y",
            "-f",
            "f32le",
            "-ar",
            "48000",
            "-i",
            "-",
            "-af",
            "alimiter=limit=0.87:level=0:latency=1",
            str(result),
        ],
        input=(speech + bed).astype("<f4").tobytes(),
        check=True,
    )
    return result


def draw(n, timing):
    if n < cover_frames:
        return quadro(1, 0.65 + n / fps, 11, "", True)
    pos = n * step
    i = max(j for j, (start, _) in enumerate(timing) if start <= pos)
    base, mapping = timing[i]
    t = mapping.searchsorted(pos - base) / rate
    caption = next(txt for start, txt in reversed(script[i]) if start <= t)
    return quadro(i + 1, t, len(mapping) / rate, caption)


def render():
    speech, timing = prepare()
    frames = int(np.ceil(len(speech) / step))
    draw(0, timing).write_to_png(str(out / "capa.png"))
    natural = out / (name + "_natural.mp4")
    short = out / (name + ".mp4")
    audio = mix(speech, timing, 1, frames)
    settings = [
        "-c:v",
        "libx264",
        "-threads",
        "4",
        "-preset",
        "veryfast",
        "-crf",
        "17",
        "-pix_fmt",
        "yuv420p",
        "-c:a",
        "aac",
        "-b:a",
        "160k",
        "-movflags",
        "+faststart",
    ]
    cmd = [
        "ffmpeg",
        "-v",
        "error",
        "-y",
        "-f",
        "rawvideo",
        "-pix_fmt",
        "bgr0",
        "-s",
        "1080x1920",
        "-r",
        "60",
        "-i",
        "-",
        "-i",
        str(audio),
        *settings,
        str(natural),
    ]
    with sp.Popen(cmd, stdin=sp.PIPE) as proc:
        for n in range(frames):
            if n % 600 == 0:
                print(n, frames, flush=True)
            surface = draw(n, timing)
            proc.stdin.write(surface.get_data())
        proc.stdin.close()
        if proc.wait():
            raise RuntimeError("Falha no render")
    count = min(frames, 52 * fps)
    speed = frames / count
    audio = mix(speech, timing, speed, count)
    sp.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-y",
            "-i",
            str(natural),
            "-i",
            str(audio),
            "-map",
            "0:v",
            "-map",
            "1:a",
            "-vf",
            f"setpts=PTS/{speed},fps=60",
            "-t",
            str(count / fps),
            *settings,
            str(short),
        ],
        check=True,
    )
    with zipfile.ZipFile(out / (name + "_render.zip"), "w") as archive:
        for file in [short, out / "capa.png"]:
            archive.write(file, file.name)


if __name__ == "__main__":
    render()
