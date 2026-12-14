"""Sons das feras (p216.340): rugido de onça (o "serrote" — grunhidos roucos em série) e rosnado/rugido de urso.
Sintetizados aqui (pulsos glóticos com tremor + filtros de formante + sopro), sem serviço externo.
Saída: assets/audio/sfx/fera-onca.mp3 e fera-urso.mp3. Re-executável (semente fixa)."""
import os, subprocess, tempfile, wave
import numpy as np
from scipy.signal import butter, lfilter, sosfilt

SR = 44100
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "audio", "sfx")
rng = np.random.default_rng(7)


def smooth_noise(n, rate, scale):
    k = max(2, int(n * rate / SR) + 2)
    pts = rng.standard_normal(k) * scale
    return np.interp(np.linspace(0, k - 1, n), np.arange(k), pts)


def pulses(f0, jitter=.08, shimmer=.25, sub=0.0):
    """trem de pulsos glóticos com frequência variável f0 (array) — voz rouca de animal"""
    n = len(f0)
    f = f0 * (1 + smooth_noise(n, 30, jitter))
    ph = np.cumsum(f / SR)
    out = np.zeros(n)
    idx = np.nonzero(np.diff(np.floor(ph)) > 0)[0]
    amp = 1 + rng.standard_normal(len(idx)) * shimmer
    for j, i in enumerate(idx):
        a = abs(amp[j]) * (1 + sub * (j % 2))          # subharmônico: pulsos alternados mais fortes
        L = min(n - i, int(SR / max(f[i], 20)))
        t = np.arange(L) / SR
        out[i:i + L] += a * np.exp(-t * 900) * (1 - t * 300).clip(0)
    return out


def formants(x, fs, bws, gains):
    y = np.zeros_like(x)
    for fc, bw, g in zip(fs, bws, gains):
        lo, hi = max(30, fc - bw / 2), min(SR / 2 - 100, fc + bw / 2)
        sos = butter(2, [lo, hi], btype="band", fs=SR, output="sos")
        y += g * sosfilt(sos, x)
    return y


def env(n, a, r, curve=2.0):
    t = np.linspace(0, 1, n)
    e = np.minimum(1, t / max(a, 1e-3)) * (1 - np.clip((t - (1 - r)) / r, 0, 1)) ** curve
    return e


def breath(n, lo, hi):
    sos = butter(2, [lo, hi], btype="band", fs=SR, output="sos")
    return sosfilt(sos, rng.standard_normal(n))


def soft_clip(x, d):
    return np.tanh(x * d) / np.tanh(d)


def onca():
    """o 'serrote' da onça: 6 grunhidos ásperos, alternando expiração (forte) e inspiração (fraca), acelerando"""
    parts = []
    gaps = [.17, .15, .14, .13, .12, .11]
    for k, g in enumerate(gaps):
        ex = k % 2 == 0
        d = .30 if ex else .22
        n = int(SR * d)
        t = np.linspace(0, 1, n)
        f0 = (78 if ex else 64) * (1 + .25 * np.sin(np.pi * t)) * (1 - .1 * t)
        v = pulses(f0, jitter=.12, shimmer=.45, sub=.6)
        v = formants(v, [380, 900, 1900, 3100], [260, 420, 700, 1200], [1.0, .75, .35, .12])
        b = breath(n, 500, 4200) * (.35 if ex else .55)
        s = (v / (np.abs(v).max() + 1e-9) + b * .5) * env(n, .12, .55, 1.6) * (1 if ex else .62)
        parts.append(s)
        parts.append(np.zeros(int(SR * g)))
    y = np.concatenate(parts)
    y = soft_clip(y * 1.6, 2.2)
    return y


def urso():
    """urso: rosnado grave que cresce num rugido aberto e volta ao rosnado"""
    d = 1.75
    n = int(SR * d)
    t = np.linspace(0, 1, n)
    swell = np.exp(-((t - .45) / .22) ** 2)
    f0 = 42 + 40 * swell + 6 * np.sin(2 * np.pi * 5.5 * t * d)       # tremor do rosnado
    v = pulses(f0, jitter=.16, shimmer=.55, sub=.9)
    closed = formants(v, [240, 560, 1150], [180, 300, 500], [1.0, .5, .18])
    open_ = formants(v, [420, 980, 2100, 3000], [320, 520, 900, 1300], [1.0, .85, .45, .18])
    o = np.clip(swell * 1.3, 0, 1)
    y = closed * (1 - o) / (np.abs(closed).max() + 1e-9) + open_ * o / (np.abs(open_).max() + 1e-9)
    y += breath(n, 200, 2600) * (.18 + .35 * swell) * .4
    # rumor de peito por baixo
    y += sosfilt(butter(2, 110, btype="low", fs=SR, output="sos"), v) / (np.abs(v).max() + 1e-9) * .9
    y *= env(n, .08, .3, 1.4) * (.55 + .45 * swell)
    return soft_clip(y * 1.4, 2.6)


def save(name, y, lp=4200):
    y = sosfilt(butter(4, lp, btype="low", fs=SR, output="sos"), y)
    y = y / (np.abs(y).max() + 1e-9) * .89
    fade = int(SR * .02)
    y[-fade:] *= np.linspace(1, 0, fade)
    with tempfile.TemporaryDirectory() as td:
        w = os.path.join(td, "a.wav")
        with wave.open(w, "wb") as f:
            f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR)
            f.writeframes((y * 32767).astype("<i2").tobytes())
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", w, "-b:a", "96k", os.path.join(OUT, name + ".mp3")], check=True)
    print(name, f"{len(y) / SR:.2f}s")


if __name__ == "__main__":
    save("fera-onca", onca())
    save("fera-urso", urso(), 3200)
