"""Falas dos heróis no Refúgio: gera a voz em inglês por classe (Kokoro local), registra no manifesto e gera o bloco do bundle."""
import json, os, re, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAN = os.path.join(ROOT, "assets/audio/voice/voice-manifest.json"); OUT = os.path.join(ROOT, "assets/audio/voice/en")
VOZ = {"WARRIOR": "am_michael", "ARCHER": "am_adam", "BERSERKER": "am_onyx", "HUNTER": "am_puck", "NECROMANCER": "bm_fable",
       "DRUID": "bm_lewis", "MAGE": "bf_emma", "SHAMAN": "af_sarah", "ROGUE": "af_nicole"}
def fnv(t):
    t = ' '.join(str(t or '').strip().split()); h = 0x811c9dc5; b = t.encode('utf-16le')
    for i in range(0, len(b), 2): h ^= b[i] | (b[i + 1] << 8); h = (h * 0x01000193) & 0xFFFFFFFF
    return f'{h:08x}'
J = json.load(open(os.path.join(ROOT, "scripts/refugio_herois_falas.json"), encoding="utf-8"))
src = open(os.path.join(ROOT, "scripts/source/hub-village.js"), encoding="utf-8").read()
S = r'"((?:[^"\\]|\\.)*)"'; L3 = r'L3\(' + S + ',' + S + ',' + S + r'\)'
intro = {}
for m in re.finditer(r'\b([A-Z]+):\["\w+",\[\d+,\d+\],' + L3 + ',' + L3, src):
    g = [json.loads('"' + x + '"') for x in m.groups()[1:]]
    intro[m.group(1)] = {"about": dict(pt=g[0], en=g[1], es=g[2]), "after": dict(pt=g[3], en=g[4], es=g[5])}
assert len(intro) == 9, intro.keys()
man = json.load(open(MAN, encoding="utf-8")); d = man["d"]; k = man["k"]
from kokoro_onnx import Kokoro
import soundfile as sf
kk = Kokoro("/tmp/kk/kokoro-v1.0.onnx", "/tmp/kk/voices-v1.0.bin")
def tts(text, voz, f):
    a, sr = kk.create(text, voice=voz, speed=.95, lang="en-gb" if voz[0] == "b" else "en-us")
    with tempfile.TemporaryDirectory() as td:
        w = os.path.join(td, "a.wav"); sf.write(w, a, sr)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", w, "-ac", "1", "-ar", "24000", "-b:a", "64k", f], check=True)
    return round(len(a) / sr, 2)
def reg(line, classes):
    pt = line["pt"]; i = k.get(fnv(pt)) or fnv(pt)
    for t in (line["pt"], line["en"], line["es"]): k.setdefault(fnv(t), i)
    e = d.setdefault(i, {}); by = e.setdefault("byClass", {}).setdefault("en", {}); enk = e.setdefault("_enk", {})
    for c in classes:
        f = os.path.join(OUT, f"{i}-{c}.mp3")
        if c in by and os.path.exists(f): continue
        by[c] = tts(line["en"], VOZ[c], f); enk[c] = 1
    if "en" not in e:
        c0 = classes[0]; e["en"] = by[c0]
        subprocess.run(["cp", os.path.join(OUT, f"{i}-{c0}.mp3"), os.path.join(OUT, f"{i}.mp3")], check=True)
for c, v in intro.items():
    for kx in ("about", "after"):
        if fnv(v[kx]["pt"]) in k and d.get(k[fnv(v[kx]["pt"])], {}).get("en"):
            for t in (v[kx]["pt"], v[kx]["en"], v[kx]["es"]): k.setdefault(fnv(t), k[fnv(v[kx]["pt"])])
            i = k[fnv(v[kx]["pt"])]; e = d[i]
            if c not in e.get("byClass", {}).get("en", {}):
                by = e.setdefault("byClass", {}).setdefault("en", {}); by[c] = tts(v[kx]["en"], VOZ[c], os.path.join(OUT, f"{i}-{c}.mp3")); e.setdefault("_enk", {})[c] = 1
        else: reg(v[kx], [c])
for lst in list(J["portais"].values()) + [J["gerais"]]:
    for line in lst: reg(line, list(VOZ))
json.dump(man, open(MAN, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
data = {"intro": intro, "portais": J["portais"], "gerais": J["gerais"]}
tpl = open(os.path.join(ROOT, "scripts/refugio_herois_fala.tpl.js"), encoding="utf-8").read()
open(os.path.join(ROOT, "scripts/source/refugio-herois-fala.js"), "w", encoding="utf-8").write(tpl.replace("/*__DATA__*/null", json.dumps(data, ensure_ascii=False)))
print("ok", len(intro), "heróis")
