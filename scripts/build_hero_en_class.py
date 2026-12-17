"""Gera a versão em inglês de cada herói (voz própria por classe) para as falas de herói que só tinham a voz genérica.
Usa o Kokoro local (/tmp/kk). Escreve assets/audio/voice/en/<id>-<CLASSE>.mp3 e preenche byClass.en no manifesto."""
import json, os, re, subprocess, sys, tempfile
import soundfile as sf
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAN = os.path.join(ROOT, "assets/audio/voice/voice-manifest.json")
BUNDLE = os.path.join(ROOT, "assets/index-D6qIWtA7-p209.js")
OUT = os.path.join(ROOT, "assets/audio/voice/en")
VOZ = {"WARRIOR": "am_michael", "ARCHER": "am_adam", "BERSERKER": "am_onyx", "HUNTER": "am_puck", "NECROMANCER": "bm_fable",
       "DRUID": "bm_lewis", "MAGE": "bf_emma", "SHAMAN": "af_sarah", "ROGUE": "af_nicole"}
found = json.load(open("/tmp/found.json"))
man = json.load(open(MAN, encoding="utf-8")); d = man["d"]
js = open(BUNDLE, encoding="utf-8").read()
EXTRA = json.load(open("/tmp/en_extra.json")) if os.path.exists("/tmp/en_extra.json") else {}
def en_of(pt, i=None):
    if i in EXTRA: return EXTRA[i]
    m = re.search(re.escape(json.dumps(pt, ensure_ascii=False)) + r'\s*:\s*("(?:[^"\\]|\\.)*")', js)
    return json.loads(m.group(1)) if m else None
from kokoro_onnx import Kokoro
k = Kokoro("/tmp/kk/kokoro-v1.0.onnx", "/tmp/kk/voices-v1.0.bin")
n = 0; sem = []
for i, (pt, _) in found.items():
    en = en_of(pt, i)
    if not en: sem.append(i); continue
    by = d[i].setdefault("byClass", {}).setdefault("en", {}); enk = d[i].setdefault("_enk", {})
    for c in d[i]["byClass"]["pt"]:
        if c in by: continue
        a, sr = k.create(en, voice=VOZ[c], speed=.95, lang="en-gb" if VOZ[c][0] == "b" else "en-us")
        with tempfile.TemporaryDirectory() as td:
            w = os.path.join(td, "a.wav"); sf.write(w, a, sr)
            f = os.path.join(OUT, f"{i}-{c}.mp3")
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", w, "-ac", "1", "-ar", "24000", "-b:a", "64k", f], check=True)
        by[c] = round(len(a) / sr, 2); enk[c] = 1; n += 1
json.dump(man, open(MAN, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print("gerados", n, "sem texto EN:", sem)
