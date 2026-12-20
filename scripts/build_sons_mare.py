#!/usr/bin/env python3
"""Sons da tempestade da Maré (p216.363) — sintetizados aqui (sem serviço externo):
  assets/audio/sfx/mare.mp3 (laço: maré alta e correnteza), chuva.mp3 (laço), trovao.mp3,
  cthulhu-1.mp3 (grunhido curto), cthulhu-2.mp3 (rugido longo), cthulhu-3.mp3 (gorgolejo grave)."""
import os, subprocess, tempfile
import numpy as np
from scipy import signal
from scipy.io import wavfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = os.path.join(ROOT, "assets/audio/sfx"); SR = 44100
rng = np.random.RandomState(216)
def fftfilt(x, lo=None, hi=None, slope=4):   # filtro em frequência (circular: serve para laços sem emenda)
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); g = np.ones_like(f)
    if lo: g *= 1 / (1 + (lo / np.maximum(f, 1e-3)) ** slope)
    if hi: g *= 1 / (1 + (f / hi) ** slope)
    return np.fft.irfft(X * g, len(x))
def norm(x, peak=.9): return x / (np.abs(x).max() + 1e-9) * peak
def save(name, x, af=""):
    x = np.clip(x, -1, 1); w = (x * 32767).astype(np.int16)
    with tempfile.TemporaryDirectory() as td:
        p = os.path.join(td, "a.wav"); wavfile.write(p, SR, w)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", p] + (["-af", af] if af else []) + ["-ac", "1", "-b:a", "112k", os.path.join(OUT, name)], check=True)
    print(name, round(len(x) / SR, 2), "s")
t = lambda d: np.arange(int(d * SR)) / SR
# ── maré: ruído marrom + ondas que sobem e quebram (12 s, períodos que dividem 12 → laço sem emenda) ──
D = 12; tt = t(D); n = len(tt)
base = fftfilt(rng.randn(n), lo=30, hi=420, slope=3); base = norm(base, .5)
surge = 0.55 + 0.45 * np.sin(2 * np.pi * tt / 6 - 1.2) ** 2
crash = np.zeros(n)
for c0, dur in ((2.0, 3.2), (5.1, 2.4), (8.0, 3.6), (10.6, 1.8)):
    seg = np.exp(-((tt - c0 - dur * .35) % D) ** 2 / (2 * (dur * .3) ** 2))    # pico de espuma (circular em D)
    crash += seg * fftfilt(rng.randn(n), lo=300, hi=3200, slope=3)
crash = norm(crash, .6)
sub = np.sin(2 * np.pi * 46 * tt + 3 * np.sin(2 * np.pi * tt / 6)) * (.25 + .2 * surge)
mare = base * surge + crash * .8 + sub * .45
save("mare.mp3", norm(mare, .85))
# ── chuva forte (8 s, laço) ──
D = 8; n = int(D * SR); tt = t(D)
r = fftfilt(rng.randn(n), lo=1800, hi=9500, slope=3); r2 = fftfilt(rng.randn(n), lo=600, hi=2600, slope=3)
mod = 1 + .25 * fftfilt(rng.randn(n), lo=1, hi=14, slope=2) * 6
chuva = norm(r * mod * .8 + r2 * .35, .8)
save("chuva.mp3", chuva)
# ── trovão (5 s): estalo + estrondo longo ──
D = 5; n = int(D * SR); tt = t(D)
crack = fftfilt(rng.randn(n), lo=500, hi=7000, slope=3) * np.exp(-tt / .06)
rum = fftfilt(rng.randn(n), lo=18, hi=150, slope=4)
env = (1 - np.exp(-tt / .18)) * np.exp(-tt / 1.6) * (1 + .5 * np.sin(2 * np.pi * 2.3 * tt) * np.exp(-tt / 1.2))
rum2 = fftfilt(rng.randn(n), lo=30, hi=260, slope=3) * np.exp(-np.abs(tt - 1.6) / .5) * .6
tro = norm(crack * .55 + rum * env + rum2, .95)
save("trovao.mp3", tro, "acompressor=threshold=-20dB:ratio=3,alimiter=limit=0.95")
# ── grunhidos do Cthulhu ──
def formant(x, fc, bw, g=1.0):
    b, a = signal.iirpeak(fc / (SR / 2), fc / bw); return signal.lfilter(b, a, x) * g
def voice(dur, f0a, f0b, gargle, vowel, vib=5.0, dist=3.0, hiss=.18, shape=None, bubbles=0):
    tt = t(dur); n = len(tt); f0 = np.interp(tt, [0, dur * .35, dur], [f0a, f0b * 1.08, f0b]) * (1 + .03 * np.sin(2 * np.pi * vib * tt))
    ph = 2 * np.pi * np.cumsum(f0) / SR
    src = sum(np.sin(k * ph) / k ** .8 for k in range(1, 18))                  # serra suave (glote)
    src += .6 * np.sin(.5 * ph)                                                # subharmônico (bicho grande)
    src *= (1 + .55 * np.sign(np.sin(2 * np.pi * gargle * tt)) * .5 + .0)       # gorgolejo
    x = src + hiss * signal.lfilter(*signal.butter(2, [400 / (SR / 2), 3500 / (SR / 2)], "band"), rng.randn(n))
    y = sum(formant(x, fc, bw, g) for fc, bw, g in vowel)
    y = np.tanh(dist * y / (np.abs(y).max() + 1e-9))
    if bubbles:
        bub = np.zeros(n)
        for _ in range(bubbles):
            c = rng.randint(int(n * .1), int(n * .9)); L = int(SR * rng.uniform(.04, .09)); k = np.arange(L)
            bub[c:c + L] += np.sin(2 * np.pi * (180 + 600 * k / L) * k / SR) * np.exp(-k / (L * .3)) * .5
        y += bub * np.abs(y).max()
    env = shape(tt) if shape else np.minimum(1, tt / .05) * np.minimum(1, (dur - tt) / .12)
    y = signal.lfilter(*signal.butter(3, 2600 / (SR / 2), "low"), y) * env
    return norm(y, .95)
U = [(300, 90, 1.0), (850, 140, .6), (2100, 250, .25)]      # "uh"
A = [(650, 110, 1.0), (1150, 150, .7), (2500, 260, .25)]    # "ah"
O = [(420, 100, 1.0), (760, 120, .7), (2300, 240, .2)]      # "oh"
save("cthulhu-1.mp3", voice(.95, 70, 48, 26, U, shape=lambda x: np.minimum(1, x / .04) * np.exp(-np.maximum(0, x - .25) / .35)), "aecho=0.7:0.5:90:0.28,acompressor=threshold=-18dB:ratio=3,volume=2.2,alimiter=limit=0.95")
save("cthulhu-2.mp3", voice(2.4, 52, 38, 17, A, vib=3.2, dist=4, shape=lambda x: np.minimum(1, x / .25) * np.where(x < 1.6, 1, np.exp(-(x - 1.6) / .35))), "aecho=0.8:0.55:120|230:0.35|0.22,acompressor=threshold=-18dB:ratio=3,volume=2.2,alimiter=limit=0.95")
save("cthulhu-3.mp3", voice(1.7, 62, 44, 31, O, vib=7.5, dist=3.5, bubbles=12, shape=lambda x: np.minimum(1, x / .08) * np.exp(-np.maximum(0, x - .5) / .7)), "aecho=0.7:0.5:70:0.3,acompressor=threshold=-18dB:ratio=3,volume=2.2,alimiter=limit=0.95")
