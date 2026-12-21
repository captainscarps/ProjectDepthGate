#!/usr/bin/env python3
"""Sons da tempestade da Maré (p216.363; reescrito em camadas na p216.379: mar bravo, ondas, chuva, vento, trovões perto/longe) — sintetizados aqui (sem serviço externo):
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
# ── p216.379: ambiente da tempestade em camadas (todos os laços são circulares: sem emenda) ──
def circ(x, k):   # envelope circular de uma onda que acontece em k (segundos) com largura do filtro
    return x
def bump(tt, D, c0, rise, fall):   # pulso assimétrico circular: sobe em `rise` s e cai em `fall` s
    d = ((tt - c0 + D / 2) % D) - D / 2
    return np.where(d < 0, np.exp(-(d / rise) ** 2), np.exp(-(d / fall) ** 2))
def band(n, lo, hi, slope=3): return fftfilt(rng.randn(n), lo=lo, hi=hi, slope=slope)
# ── ondas do mar bravo (28 s): subida (swell) → quebra → refluxo, em 8 ondas irregulares, mais o rumor grave do oceano ──
D = 28; tt = t(D); n = len(tt)
lowb, midb, hib, topb = norm(band(n, 28, 220), 1), norm(band(n, 200, 1100), 1), norm(band(n, 900, 5200), 1), norm(band(n, 3500, 11000), 1)
sea = np.zeros(n); thump = np.zeros(n)
for c0, sz in ((2.4, 1.0), (6.1, .8), (9.0, 1.15), (12.7, .9), (16.2, 1.2), (19.4, .85), (22.9, 1.05), (26.0, .75)):
    swell = bump(tt, D, c0 - 1.4, 1.5, .9)            # a água sobe
    crash = bump(tt, D, c0, .12, .75)                 # quebra
    wash = bump(tt, D, c0 + 1.5, .5, 1.9)             # refluxo (chiado que desce pela areia)
    sea += sz * (swell * (lowb * .9 + midb * .55) + crash * (midb * .7 + hib * 1.0 + topb * .55) + wash * (hib * .55 + topb * .35 + midb * .25))
    thump += sz * crash * np.sin(2 * np.pi * (52 - 14 * (((tt - c0) % D) / 1.2).clip(0, 1)) * tt)
rumble = norm(band(n, 20, 120, 4), 1) * (.45 + .25 * np.sin(2 * np.pi * tt / 14 + 1))
mare = norm(sea, .7) + thump * .22 + rumble * .35
save("mare.mp3", norm(mare, .9), "acompressor=threshold=-22dB:ratio=2.2:attack=30:release=300")
# ── ondas isoladas (quebram nos rochedos): 2 variações ──
for i, (dur, sz) in enumerate(((3.6, 1.0), (4.4, 1.2)), 1):
    tt = t(dur); n = len(tt)
    lb, mb, hb, tb = norm(band(n, 28, 220), 1), norm(band(n, 200, 1100), 1), norm(band(n, 900, 5200), 1), norm(band(n, 3500, 11000), 1)
    sw = np.exp(-((tt - .9) / .5) ** 2); cr = np.where(tt < 1.0, np.exp(-((tt - 1.0) / .1) ** 2), np.exp(-(tt - 1.0) / .55)); ws = np.where(tt > 1.1, np.exp(-(tt - 1.1) / 1.4) * (1 - np.exp(-(tt - 1.1) / .2)), 0)
    y = sw * (lb * .9 + mb * .5) + cr * (mb * .7 + hb + tb * .5) + ws * (hb * .5 + tb * .3)
    y += cr * np.sin(2 * np.pi * (58 - 16 * np.clip((tt - 1) / 1.2, 0, 1)) * tt) * .35
    env = np.minimum(1, tt / .08) * np.minimum(1, (dur - tt) / .5)
    save(f"onda-{i}.mp3", norm(y * env, .9), "aecho=0.6:0.4:140:0.25,acompressor=threshold=-20dB:ratio=2.5")
# ── chuva forte (14 s): chiado + gotas individuais + tambor nas pedras + respingo ──
D = 14; n = int(D * SR); tt = t(D)
hiss = norm(band(n, 2200, 11000), 1); body = norm(band(n, 500, 2800), 1); drum = norm(band(n, 120, 520), 1)
gust = 1 + .22 * norm(fftfilt(rng.randn(n), lo=.15, hi=.9, slope=2), 1)
imp = (rng.rand(n) < 900 / SR) * rng.rand(n) ** 2; kern = np.exp(-np.arange(int(SR * .006)) / (SR * .0016)) * np.sin(2 * np.pi * 2400 * np.arange(int(SR * .006)) / SR)
drops = np.real(np.fft.ifft(np.fft.fft(imp) * np.fft.fft(kern, n))); drops = norm(drops, 1)
imp2 = (rng.rand(n) < 140 / SR) * (.4 + rng.rand(n)); k2 = np.exp(-np.arange(int(SR * .03)) / (SR * .007)) * np.sin(2 * np.pi * 520 * np.arange(int(SR * .03)) / SR)
plops = norm(np.real(np.fft.ifft(np.fft.fft(imp2) * np.fft.fft(k2, n))), 1)
chuva = (hiss * .55 + body * .45 + drum * .22 + drops * .5 + plops * .22) * gust
save("chuva.mp3", norm(chuva, .85), "acompressor=threshold=-22dB:ratio=2")
# ── vento uivando (18 s) ──
D = 18; n = int(D * SR); tt = t(D)
g1 = np.clip(.5 + norm(fftfilt(rng.randn(n), lo=.06, hi=.35, slope=3), 1) * .9, 0, 1) ** 1.6
g2 = np.clip(.5 + norm(fftfilt(rng.randn(n), lo=.12, hi=.7, slope=3), 1) * .8, 0, 1) ** 1.3
w = norm(band(n, 90, 520, 3), 1) * (.35 + g1) + norm(band(n, 380, 1500, 4), 1) * g2 * .6 + norm(band(n, 1400, 3800, 3), 1) * g1 * .18
f0 = 520 + 260 * norm(fftfilt(rng.randn(n), lo=.05, hi=.3, slope=3), 1) + 70 * np.sin(2 * np.pi * 5.5 * tt)
whistle = np.sin(2 * np.pi * np.cumsum(f0) / SR) * g1 ** 3 * .12 * np.sin(np.pi * ((tt / D * 3) % 1)) ** .5
save("vento.mp3", norm(w + whistle, .8), "acompressor=threshold=-24dB:ratio=2")
# ── trovões: um perto (estalo + estrondo rolando) e um longe (só o rumor) ──
def thunder(D, near, seed_off):
    tt = t(D); n = len(tt); rr = np.random.RandomState(216 + seed_off)
    rum = fftfilt(rr.randn(n), lo=16, hi=130 if near else 90, slope=4); rum2 = fftfilt(rr.randn(n), lo=28, hi=300 if near else 160, slope=3)
    roll = sum(np.exp(-((tt - c) / w_) ** 2) * a for c, w_, a in ((.35, .22, 1), (1.1, .5, .8), (2.0, .7, .9), (3.1, .9, .6), (4.3, 1.1, .45), (5.6, 1.2, .3)))
    onset = (1 - np.exp(-tt / (.1 if near else .6)))
    y = (rum * .8 + rum2 * .5) * roll * onset * np.exp(-tt / (3.2 if near else 5.0))
    if near:
        crack = fftfilt(rr.randn(n), lo=700, hi=9000, slope=3) * np.exp(-tt / .05) + .5 * fftfilt(rr.randn(n), lo=300, hi=2500, slope=3) * np.exp(-tt / .18)
        y = y * 1.0 + crack * .9
    return norm(y, .95)
save("trovao.mp3", thunder(7, True, 0), "acompressor=threshold=-20dB:ratio=3,alimiter=limit=0.95")
save("trovao-longe.mp3", thunder(9, False, 1), "lowpass=f=1400,aecho=0.7:0.5:300:0.3,volume=1.3")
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
# p216.379: nivela os laços novos no volume do jogo (o compressor deixa tudo baixo); os grunhidos do Cthulhu seguem os da p216.363 (não regerar)
for _n, _g in (("mare", 7), ("chuva", 5), ("vento", 5), ("onda-1", 10), ("onda-2", 10), ("trovao-longe", 4)):
    _p = os.path.join(OUT, _n + ".mp3"); _t = _p + ".tmp.mp3"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", _p, "-af", f"volume={_g}dB,alimiter=limit=0.93", "-ac", "1", "-b:a", "112k", _t], check=True); os.replace(_t, _p)
print("ATENÇÃO: rodar o script reescreve cthulhu-1..3 com outras vozes; restaure-os do git (git checkout assets/audio/sfx/cthulhu-*.mp3)")
print("NOTA p216.379: os arquivos mare/chuva/vento/onda-1/2/trovao/trovao-longe em uso no jogo vieram do ElevenLabs (scripts/gerar_sons_eleven.py → art-src/sons-eleven, laços fechados com fusão de 0,9 s); estes sintetizados são só reserva.")
