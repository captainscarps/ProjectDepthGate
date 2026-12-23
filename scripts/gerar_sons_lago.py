#!/usr/bin/env python3
"""Sons do lago do Coração da Floresta (corte de árvore e balde) — ElevenLabs sound-generation. Chave em ELEVENLABS_API_KEY.
Saída: assets/audio/ambient/bioma/lago-*.mp3"""
import json, os, urllib.request
O = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets/audio/ambient/bioma")
S = [("lago-corte", "single axe chop into a living tree trunk, sharp solid wooden thunk, close, outdoors, no music", .6), ("lago-queda", "small tree creaking, cracking and falling onto grass with leaves rustling and a soft thud, no music", 2.4), ("lago-balde", "wooden bucket dipped into a calm lake, scooping water and lifted out dripping, no music", 1.8)]
for n, t, d in S:
    p = os.path.join(O, n + ".mp3")
    if os.path.exists(p): continue
    rq = urllib.request.Request("https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_96", json.dumps({"text": t, "duration_seconds": d, "prompt_influence": .6}).encode(),
                                {"xi-api-key": os.environ["ELEVENLABS_API_KEY"], "Content-Type": "application/json"})
    open(p, "wb").write(urllib.request.urlopen(rq, timeout=120).read()); print(n, os.path.getsize(p))
