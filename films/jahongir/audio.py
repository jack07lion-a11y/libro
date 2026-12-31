"""Ovoz + tabiiy tovushlar (koddan) + musiqa. python3 audio.py <chiqish.wav>"""
import subprocess, sys
import numpy as np
from animate import CLIPS, VOICES, SR, DUR

N = int(DUR * SR)
rng = np.random.default_rng(7)


def place(bus, x, at, gain=1.0):
    i = int(at * SR)
    x = x if x.ndim == 2 else np.stack([x, x], 1)
    n = min(len(x), N - i)
    bus[i:i + n] += x[:n] * gain


def tt(d):
    return np.arange(int(d * SR)) / SR


def noise(d, smooth):
    x = rng.standard_normal(int(d * SR))
    return np.convolve(x, np.ones(smooth) / smooth, "same") * smooth ** .5


def whoosh(d=.5):
    return noise(d, 24) * np.sin(np.linspace(0, np.pi, int(d * SR))) ** 2 * .2


def boom():
    t = tt(.9)
    return np.sin(2 * np.pi * (70 * t - 20 * t * t)) * np.exp(-5 * t) * .8 + noise(.9, 90) * np.exp(-8 * t) * .35


def ding(f, d=.7):
    t = tt(d)
    return (np.sin(2 * np.pi * f * t) + .4 * np.sin(2 * np.pi * f * 2.76 * t)) * np.exp(-6 * t) * .18


def tick(f=1500):
    t = tt(.08)
    return np.sin(2 * np.pi * f * t) * np.exp(-60 * t) * .35


def pop():
    t = tt(.14)
    return np.sin(2 * np.pi * (300 * t + 2500 * t * t)) * np.exp(-25 * t) * .3


voice, fx = np.zeros((N, 2)), np.zeros((N, 2))
for name, at, *_ in VOICES:
    c = CLIPS[name]
    place(voice, c, at, .14 / (np.sqrt((c[np.abs(c[:, 0]) > .02] ** 2).mean()) + 1e-6))

wind = noise(14.6, 200) * (.6 + .4 * np.sin(tt(14.6) * 1.7)) * .035
place(fx, wind, 0)
for at in (4.05, 9.55, 14.45, 20.45, 24.85):
    place(fx, whoosh(), at)
place(fx, whoosh(.75), 4.15, 1.3)
place(fx, boom(), 4.9)
for i in range(22):  # pul shitiri
    place(fx, noise(.05, 4) * np.hanning(int(.05 * SR)) * .12, 5.0 + i * .08)
place(fx, whoosh(.7), 9.65)
place(fx, boom(), 10.35, .6)
for i, f in enumerate((1047, 1319, 1568, 2093)):
    place(fx, ding(f), 11.35 + i * .09)
for at in (14.8, 15.05, 18.95, 33.0 + 5.9 - .5, 33.0 + 5.9 - .25):
    place(fx, pop(), at)
for k in range(9):
    place(fx, tick(1500 if k % 2 else 1100), 20.6 + .2 + k * .3)
for i, f in enumerate((784, 988, 1175, 1568)):
    place(fx, ding(f, 1.2), 23.35 + i * .07, 1.3)
for i in range(7):
    place(fx, pop(), 25.4 + i * .45 + .3)
    place(fx, noise(.3, 8) * np.hanning(int(.3 * SR)) * .07, 25.2 + i * .5)
place(fx, whoosh(.8), 29.2, 1.4)
for i in range(10):
    place(fx, ding(1568 + 130 * (i % 5), .5), 29.8 + i * .11, .6)
for i in range(40):  # qushlar
    at = 29.6 + rng.random() * 11
    t = tt(.09)
    place(fx, np.sin(2 * np.pi * (3200 * t + rng.integers(-9, 9) * 900 * t * t)) * np.hanning(len(t)) * .025, at)

raw = subprocess.run(["ffmpeg", "-v", "error", "-i", "audio/music.mp3", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
m = np.frombuffer(raw, np.float32).reshape(-1, 2)[:N]
music = np.zeros((N, 2))
music[:len(m)] = m
music *= .075 / (np.sqrt((music ** 2).mean()) + 1e-6)
# gap paytida musiqa pasayadi
env = np.convolve(np.abs(voice[:, 0]), np.ones(SR // 5) / (SR // 5), "same")
music *= (1 - .65 * np.clip(env / .04, 0, 1))[:, None]
fade = np.clip((DUR - np.arange(N) / SR) / 1.2, 0, 1)[:, None]
mix = np.clip((voice + fx + music) * fade, -1, 1).astype(np.float32)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-i", "-",
                "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-ar", str(SR), sys.argv[1]], input=mix.tobytes(), check=True)
