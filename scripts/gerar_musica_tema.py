#!/usr/bin/env python3
"""Música tema dos vídeos do Depthgate (trailers e Reels) — ElevenLabs Music (/v1/music).
Saída: scripts/art-src/musica-tema/<nome>.mp3 (pula o que já existe). Chave: ELEVENLABS_API_KEY.
Uso: ELEVENLABS_API_KEY=... python3 scripts/gerar_musica_tema.py [nome…]"""
import json, os, sys, urllib.request, urllib.error
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "scripts/art-src/musica-tema"); os.makedirs(OUT, exist_ok=True)
K = os.environ["ELEVENLABS_API_KEY"]
M = {
 "tema-a": ("Original epic dark fantasy action RPG trailer theme, instrumental only. Starts dark and mysterious with a deep "
            "drone, a low cello motif and distant cavern echoes, then a rising string ostinato and booming taiko and war "
            "drums build tension, and at about 9 seconds it explodes into a powerful heroic main theme with full orchestra, "
            "huge low brass, wordless epic choir and driving percussion, ending on a massive final hit with a short reverb "
            "tail. Cinematic, adventurous, sense of descending into ancient dungeons and magical portals. No vocals, no lyrics.", 32000),
 "tema-b": ("Original instrumental theme for a dark fantasy dungeon crawler video game trailer: heavy cinematic hybrid orchestra, "
            "pulsing low synth and fast staccato strings from the start, punchy epic drums, a memorable heroic horn melody, "
            "dark choir pads, big drum fills between sections, rising tension and a triumphant climax, ending with a "
            "massive boom and silence. Energetic and modern, perfect for a short social media game trailer. No vocals, no lyrics.", 32000),
}
for k, (p, ms) in M.items():
    if sys.argv[1:] and k not in sys.argv[1:]: continue
    dst = os.path.join(OUT, k + ".mp3")
    if os.path.exists(dst): continue
    req = urllib.request.Request("https://api.elevenlabs.io/v1/music?output_format=mp3_44100_192", method="POST",
        data=json.dumps({"prompt": p, "music_length_ms": ms, "model_id": "music_v1"}).encode(),
        headers={"xi-api-key": K, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=600) as r: open(dst, "wb").write(r.read())
        print(k, os.path.getsize(dst), flush=True)
    except urllib.error.HTTPError as e:
        print(k, "ERRO", e.code, e.read()[:400]); sys.exit(1)
