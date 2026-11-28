#!/usr/bin/env python3
"""p216.149 — remonta o banco de efeitos (assets/audio/sfx/sfx-bank.mp3 + .json) com os sons do ElevenLabs
(scripts/art-src/sfx-eleven/<chave>-<n>.mp3, de scripts/gerar_sfx_eleven.py). Chaves refeitas trocam TODAS as variações;
as outras continuam com o áudio sintetizado do banco atual (recortado do mp3 existente — scripts/build_sfx_bank.py
continua sendo a fonte desses). Cada gravação: mono 44,1 kHz, silêncio das pontas cortado, volume igualado (RMS),
pico limitado e fim com fade. Também ajusta os apelidos (alias)."""
import json, os, subprocess, sys, glob, re, wave, tempfile
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SR = 44100
OUT = os.path.join(ROOT, "assets/audio/sfx"); SRC = os.path.join(ROOT, "scripts/art-src/sfx-eleven")
sys.path.insert(0, os.path.join(ROOT, "scripts")); import gerar_sfx_eleven as G
def dec(f):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).copy()
def db(x): return 20 * np.log10(max(1e-9, x))
MAXLEN = {"hurt": .9, "attack": 1.2, "bite": .9, "hit": .7, "swing": .8, "miss": .6, "dagger": .6, "dash": .6, "arrow-hit": .6}
GAIN = {"boss-": .8, "hero-": .62, "ancient-dragon": .8, "dragon-death": .75}
def clean(x, key):
    w = int(.01 * SR); n = len(x) // w
    if n < 3: return x
    env = np.sqrt(np.mean(x[:n * w].reshape(n, w) ** 2, axis=1)); pk = env.max()
    on = np.where(env > pk * 10 ** (-40 / 20))[0]
    a, b = max(0, on[0] - 1) * w, min(len(x), (on[-1] + 2) * w); x = x[a:b]
    lim = next((v for k, v in MAXLEN.items() if k in key), 3.2); L = int(lim * SR)
    if len(x) > L: x = x[:L]
    act = env[env > pk * 10 ** (-30 / 20)]; rms = float(np.sqrt(np.mean(act ** 2))) if len(act) else float(np.sqrt(np.mean(x ** 2)))
    x = x * (10 ** (-18 / 20) / max(rms, 1e-6))
    p = np.abs(x).max()
    if p > .95: x = x * (.95 / p)
    f = min(len(x) // 3, int(.04 * SR)); x[-f:] *= np.linspace(1, 0, f); fi = min(len(x) // 4, int(.003 * SR)); x[:fi] *= np.linspace(0, 1, fi)
    return x.astype(np.float32)
old = json.load(open(os.path.join(OUT, "sfx-bank.json"))); oldbuf = dec(os.path.join(OUT, "sfx-bank.mp3")); osr = old.get("sr", SR)
new = {}
for k in G.S:
    fs = sorted(glob.glob(os.path.join(SRC, f"{k}-[0-9]*.mp3")), key=lambda p: int(re.search(r"-(\d+)\.mp3$", p).group(1)))
    if fs: new[k] = [clean(dec(f), k) for f in fs]
clips, meta = [np.zeros(int(.15 * SR), np.float32)], {}; pos = .15; gap = np.zeros(int(.05 * SR), np.float32)
def add(key, vs, g):
    global pos
    out = []
    for x in vs: out.append([round(pos, 4), round(len(x) / SR, 4)]); clips.extend([x, gap]); pos += (len(x) + len(gap)) / SR
    meta[key] = {"v": out, "g": g}
for k, m in old["sounds"].items():           # mantém a ordem e o que não foi refeito
    if k in new: continue
    add(k, [oldbuf[int(a * osr):int(a * osr) + int(l * osr)] for a, l in m["v"]], m["g"])
for k, vs in new.items():
    g = next((v for p, v in GAIN.items() if k.startswith(p)), old["sounds"].get(k, {}).get("g", .6))
    add(k, vs, max(.55, min(.85, g)))
alias = {a: b for a, b in old.get("alias", {}).items() if a not in meta}
alias.update({"boss-evil-laugh-deep": "boss-laugh-male", "boss-evil-laugh-wicked": "boss-laugh-female", "troll-alert": "orc-alert", "dragon-hurt": "bigbeast-hurt",
              "mimic-alert": "mimic-hurt", "ancient-dragon-fire": "dragon-fire-breath", "ancient-dragon-bite": "dragon-bite", "boss-slam": "heavy-smash",
              "frost-warden-slam": "heavy-smash", "frost-warden-charge": "bigbeast-alert", "frost-demon-attack": "troll-attack", "golem-attack": "heavy-smash",
              "bigbeast-attack": "frost-wolf-attack", "female-attack": "harpy-attack", "zombie-attack": "zombie-hurt", "human-attack": "orc-attack", "ghost-attack": "ghost-hurt",
              "plant-attack": "wood-attack", "beast-attack": "beast-bite"})
for k in ("boss-evil-laugh-deep", "boss-evil-laugh-wicked"): meta.pop(k, None)
alias = {a: b for a, b in alias.items() if b in meta and a not in meta}
audio = np.concatenate(clips) * .95
with tempfile.TemporaryDirectory() as td:
    wv = os.path.join(td, "b.wav"); w = wave.open(wv, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(audio, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wv, "-c:a", "libmp3lame", "-b:a", "96k", "-ar", str(SR), os.path.join(OUT, "sfx-bank.mp3")], check=True)
    if "--previa" in sys.argv:   # prévia: 1 variação de cada som novo
        pv = []
        for k in new: a, l = meta[k]["v"][0]; i = int(a * SR); pv += [audio[i:i + int(l * SR)] * meta[k]["g"] / .7, np.zeros(int(.35 * SR), np.float32)]
        w = wave.open(wv, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(np.concatenate(pv), -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wv, "-b:a", "128k", sys.argv[sys.argv.index("--previa") + 1]], check=True)
json.dump({"sr": SR, "sounds": meta, "alias": alias}, open(os.path.join(OUT, "sfx-bank.json"), "w"), separators=(",", ":"))
print("sons:", len(meta), "novos:", len(new), "duração:", round(pos, 1), "s", os.path.getsize(os.path.join(OUT, "sfx-bank.mp3")) // 1024, "KB")
