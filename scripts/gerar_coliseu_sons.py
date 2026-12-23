#!/usr/bin/env python3
"""Falas da Guardiã na Morada do Descanso e no coliseu (PT e EN, voz do elenco "Aoede") e sons da torcida — ElevenLabs. Chave em ELEVENLABS_API_KEY.
Saída: assets/audio/voice/{pt,en}/<id>.mp3 + voice-manifest.json; assets/audio/ambient/bioma/torcida-*.mp3.   As falas estão em scripts/source/coliseu-falas.json"""
import json, os, sys, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import regravar_dublagem_elevenlabs as E
K = E.api_key(); C = json.load(open(E.CAST, encoding="utf-8")); M = json.load(open(E.MAN, encoding="utf-8"))
def fnv(t):
    h = 2166136261
    for u in memoryview(" ".join(t.split()).encode("utf-16-le")).cast("H"): h = ((h ^ u) * 16777619) & 0xffffffff
    return f"{h:08x}"
assert all(M["k"][k] for k in list(M["k"])[:3])
for pt, en in json.load(open("scripts/source/coliseu-falas.json", encoding="utf-8")).values():
    i = fnv(pt); M["k"][i] = i; M["k"][fnv(en)] = i; d = M["d"].setdefault(i, {})
    for l, t in (("pt", pt), ("en", en)):
        p = os.path.join(E.VOICE, l, i + ".mp3")
        if not os.path.exists(p): d[l] = E.save_mp3(E.tts(K, C["Aoede"], E.clean(t), C["_modelo"]), p); d.setdefault("el", {})["_"] = 1; print(l, d[l], t[:60])
orig = open(E.MAN, encoding="utf-8").read(); kw = {"ensure_ascii": False}
if '", "' not in orig[:400] and '": ' not in orig[:200]: kw["separators"] = (",", ":")
open(E.MAN, "w", encoding="utf-8").write(json.dumps(M, **kw))
for n, t, s in [("torcida-1", "small group of about ten people cheering and clapping in a stone amphitheater, short enthusiastic burst, no words, no music", 2.6), ("torcida-2", "small group of ten people shouting hooray in victory, clapping and whistling in a stone arena, no words, no music", 4), ("torcida-3", "small group of people gasping ooh in surprise in a stone arena, no music", 1.6)]:
    p = f"assets/audio/ambient/bioma/{n}.mp3"
    if os.path.exists(p): continue
    rq = urllib.request.Request("https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_96", json.dumps({"text": t, "duration_seconds": s, "prompt_influence": .6}).encode(), {"xi-api-key": K, "Content-Type": "application/json"})
    open(p, "wb").write(urllib.request.urlopen(rq, timeout=120).read()); print(n, os.path.getsize(p))
