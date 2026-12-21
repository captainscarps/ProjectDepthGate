#!/usr/bin/env python3
"""Sons da Mansão (terror) e do Refúgio (bosque tranquilo) pelo ElevenLabs. A chave vem SÓ de ELEVENLABS_API_KEY
(guardada fora do repo em ~/.depthgate-keys/.eleven): export ELEVENLABS_API_KEY=$(cat ~/.depthgate-keys/.eleven)
Uso: python3 scripts/gerar_sons_mansao_refugio.py [nome ...]   (pula o que já existe)
 • ambiente (canal AMBIENTE): scripts/art-src/ambiente/<bioma>-bed.mp3 / -e<n>.mp3 → depois python3 scripts/build_ambientes.py (normaliza) e atualize manifest.json
 • efeitos (canal SFX): scripts/art-src/sons-eleven/<nome>.mp3 → copiados normalizados para assets/audio/sfx/ por scripts/build_sons_mansao.py"""
import os, sys, json, time, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
KEY = os.environ.get("ELEVENLABS_API_KEY"); R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AMB = os.path.join(R, "scripts/art-src/ambiente"); SFX = os.path.join(R, "scripts/art-src/sons-eleven")
NO = " No music, no melody."
# nome: (texto, duração s ou None, laço?, destino)
S = {}
S["mansao-bed"] = ("Haunted abandoned mansion at night, deep low eerie drone, faint wind moaning through broken windows, old wood slowly creaking, distant rain on glass, unsettling and cold, seamless ambient loop" + NO, 22, True, AMB)
for i, t in enumerate([
  "A faint ghostly whisper echoing in an empty stone hall, unintelligible, chilling reverb",
  "A heavy wooden door slamming shut far away in a big empty house, long echo",
  "Footsteps slowly creaking on wooden floorboards in the room upstairs, dust falling, silence",
  "A rusty iron chain dragging slowly across a stone floor in a dark cellar, echo",
  "A distant sorrowful ghostly moan drifting through an old mansion, eerie reverb",
  "A distant child ghostly giggle echoing in an empty corridor, creepy, faint",
  "An old wooden floor groaning and a loose shutter banging in the wind"]):
    S[f"mansao-e{i}"] = (t, None, False, AMB)
for i, t in enumerate([
  "Muffled thunder rolling over a stone mansion, heard from inside, windows rattling slightly, deep long rumble",
  "Sharp thunder crack heard through thick stone walls, then a slow rolling rumble, old house",
  "Distant deep thunder rumbling slowly, heard from inside a big empty house, soft rattle of glass"]):
    S[f"mansao-trovao-{i+1}"] = (t, 6, False, SFX)
S["mansao-apagao"] = ("Candles and lights suddenly going out, a cold rushing whoosh of air, electric flicker fading, low ominous thump, haunted house", 3, False, SFX)
S["mansao-sombras"] = ("Ghostly shadows appearing in the darkness, a rising spectral shriek with a deep whooshing rumble, horror", 3, False, SFX)
S["mansao-luz"] = ("Candles flaring back to life, a soft warm whoosh and a small relieved chime, ghostly whispers fading away", 2.5, False, SFX)
S["hub-bed"] = ("Peaceful sunny woodland grove ambience, soft breeze through leaves, gentle birdsong far away, a small brook trickling, calm and relaxing, seamless ambient loop" + NO, 22, True, AMB)
for i, t in enumerate([
  "A single songbird singing a soft cheerful trill in a quiet forest",
  "Two small birds calling back and forth gently in the trees, peaceful morning",
  "A gentle breeze rustling through green leaves, soft and brief",
  "Water trickling softly over smooth stones in a small forest stream"]):
    S[f"hub-e{i}"] = (t, None, False, AMB)
def gen(n):
    txt, dur, loop, D = S[n]; f = os.path.join(D, n + ".mp3")
    if os.path.exists(f): return n + " já existe"
    body = {"text": txt, "prompt_influence": .55, "model_id": "eleven_text_to_sound_v2"}; dur and body.update(duration_seconds=dur); loop and body.update(loop=True)
    for t in range(4):
        try:
            rq = urllib.request.Request("https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_128", json.dumps(body).encode(), {"xi-api-key": KEY, "Content-Type": "application/json"})
            with urllib.request.urlopen(rq, timeout=200) as r: data = r.read()
            os.makedirs(D, exist_ok=True); open(f, "wb").write(data); return f"{n} {len(data)} bytes"
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503) and t < 3: time.sleep(8 * (t + 1)); continue
            return f"{n} ERRO HTTP {e.code} {e.read()[:200]}"
if __name__ == "__main__":
    if not KEY: sys.exit("defina ELEVENLABS_API_KEY (veja o cabeçalho)")
    # os eventos antigos do refúgio (latido, coruja…) ficam de fora: os novos têm os mesmos nomes
    with ThreadPoolExecutor(4) as ex:
        for r in ex.map(gen, sys.argv[1:] or list(S)): print(r, flush=True)
