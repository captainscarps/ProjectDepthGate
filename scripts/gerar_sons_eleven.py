#!/usr/bin/env python3
"""Sons ambiente da Maré pelo ElevenLabs (text-to-sound). A chave vem SÓ da variável de ambiente ELEVENLABS_API_KEY
(guardada fora do repositório em ~/.depthgate-keys/.eleven): export ELEVENLABS_API_KEY=$(cat ~/.depthgate-keys/.eleven)
Uso: python3 scripts/gerar_sons_eleven.py [nome ...]   → grava em scripts/art-src/sons-eleven/<nome>.mp3 (rascunho; o jogo só usa depois de aprovado)
Cada pedido gasta créditos da conta; os laços usam loop=true quando o modelo aceita."""
import os, sys, json, urllib.request
KEY = os.environ.get("ELEVENLABS_API_KEY"); OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts/art-src/sons-eleven")
SONS = {
 "mare":         ("Violent stormy sea at night, huge waves surging and crashing against rocky cliffs, deep ocean roar, seamless ambient loop", 22, True),
 "chuva":        ("Heavy torrential rain pouring on wet stone and sea, thick steady downpour with distant wind, seamless ambient loop", 15, True),
 "vento":        ("Howling storm wind over the open sea at night, strong gusts rising and falling, eerie whistling, seamless ambient loop", 18, True),
 "onda-1":       ("A single large ocean wave crashing hard against rocks with foam and a long hissing backwash", 4, False),
 "onda-2":       ("Big stormy sea wave slamming a stone pier, heavy splash and receding water", 4, False),
 "trovao":       ("Close powerful thunderclap with a sharp crack followed by a long deep rolling rumble", 7, False),
 "trovao-longe": ("Distant thunder rolling slowly across the sea, low muffled rumble", 9, False),
}
def gen(nome):
    txt, dur, loop = SONS[nome]
    body = {"text": txt, "duration_seconds": dur, "prompt_influence": .55, "model_id": "eleven_text_to_sound_v2"}
    loop and body.update(loop=True)
    rq = urllib.request.Request("https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_128", json.dumps(body).encode(), {"xi-api-key": KEY, "Content-Type": "application/json"})
    with urllib.request.urlopen(rq, timeout=100) as r: data = r.read()
    os.makedirs(OUT, exist_ok=True); open(os.path.join(OUT, nome + ".mp3"), "wb").write(data); print(nome, len(data), "bytes")
if __name__ == "__main__":
    if not KEY: sys.exit("defina ELEVENLABS_API_KEY (veja o cabeçalho)")
    for n in sys.argv[1:] or SONS: gen(n)
