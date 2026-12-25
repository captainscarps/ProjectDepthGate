#!/usr/bin/env python3
"""Sons da Fazenda do Ziel — ElevenLabs sound-generation. Chave em ELEVENLABS_API_KEY. Saída: assets/audio/ambient/bioma/fz-*.mp3"""
import json, os, urllib.request
O = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets/audio/ambient/bioma")
S = [("fz-galinha", "one hen clucking softly twice, close, outdoors farm, no music", 1.3), ("fz-galo", "a rooster crowing once in the distance, farm morning, no music", 2.4), ("fz-vaca", "a single calm cow moo, medium distance, no music", 2.0),
     ("fz-porco", "a pig grunting and snorting briefly, close, no music", 1.3), ("fz-ave", "small songbird chirping two short tweets and wing flutter inside an aviary, no music", 1.2)]
for n, t, d in S:
    p = os.path.join(O, n + ".mp3")
    if os.path.exists(p): continue
    rq = urllib.request.Request("https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_96", json.dumps({"text": t, "duration_seconds": d, "prompt_influence": .6}).encode(), {"xi-api-key": os.environ["ELEVENLABS_API_KEY"], "Content-Type": "application/json"})
    open(p, "wb").write(urllib.request.urlopen(rq, timeout=120).read()); print(n, os.path.getsize(p))
