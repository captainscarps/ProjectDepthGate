#!/usr/bin/env python3
"""Final do jogo: narração em inglês (Kokoro, voz local) + bloco JS do epílogo.
Lê scripts/final_narrado.json; grava assets/audio/voice/en/<hash>.mp3, atualiza voice-manifest.json e gera scripts/source/final-narrado.js.
Uso: python3 scripts/build_final_narrado.py [--sem-audio]    (precisa de /tmp/kk/kokoro-v1.0.onnx e voices-v1.0.bin)"""
import json, os, sys, hashlib, subprocess, wave
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "scripts/final_narrado.json"), encoding="utf-8"))
MAN = os.path.join(ROOT, "assets/audio/voice/voice-manifest.json")
OUT = os.path.join(ROOT, "assets/audio/voice/en")

def fnv(t):
    t = ' '.join(str(t or '').strip().split()); h = 0x811c9dc5
    b = t.encode('utf-16le')
    for i in range(0, len(b), 2):
        h ^= b[i] | (b[i + 1] << 8); h = (h * 0x01000193) & 0xFFFFFFFF
    return f'{h:08x}'

paras = D["recap"] + D["seal"] + D["break"] + D["fight"]
man = json.load(open(MAN, encoding="utf-8"))
if "--sem-audio" not in sys.argv:
    from kokoro_onnx import Kokoro
    k = Kokoro("/tmp/kk/kokoro-v1.0.onnx", "/tmp/kk/voices-v1.0.bin")
    for p in paras:
        h = fnv(p["pt"]); f = os.path.join(OUT, h + ".mp3")
        a, sr = k.create(p["en"], voice=D["voice"], speed=0.88, lang="en-gb")
        a = np.concatenate([np.zeros(int(sr * .15)), a, np.zeros(int(sr * .35))])
        wav = f"/tmp/fn_{h}.wav"
        with wave.open(wav, "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes())
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-ac", "1", "-ar", "24000", "-codec:a", "libmp3lame", "-b:a", "64k", f], check=True)
        os.remove(wav)
        man["k"][h] = h
        man["d"][h] = {"en": round(len(a) / sr, 2)}
        man["s"][h] = {"en": hashlib.md5(p["en"].encode()).hexdigest()[:10]}
        print(h, man["d"][h]["en"], p["en"][:50], flush=True)
    for mp in (MAN, os.path.join(ROOT, "Projeto atualizado/assets/audio/voice/voice-manifest.json")):
        if os.path.isdir(os.path.dirname(mp)):
            json.dump(man, open(mp, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
data = {k: [p["pt"] for p in D[k]] for k in ("recap", "seal", "break", "fight")}
en = {p["pt"]: p["en"] for p in paras}; es = {p["pt"]: p["es"] for p in paras}
tpl = open(os.path.join(ROOT, "scripts/final_narrado.tpl.js"), encoding="utf-8").read()
js = (tpl.replace("/*DATA*/", json.dumps(data, ensure_ascii=False)).replace("/*EN*/", json.dumps(en, ensure_ascii=False)).replace("/*ES*/", json.dumps(es, ensure_ascii=False)))
open(os.path.join(ROOT, "scripts/source/final-narrado.js"), "w", encoding="utf-8").write(js)
print("OK", len(paras), "parágrafos")
