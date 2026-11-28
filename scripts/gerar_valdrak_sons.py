#!/usr/bin/env python3
"""p216.145 — sons de Valdrak (ElevenLabs Sound Effects): a FESTA da colheita (ato 1) e a INVASÃO dos Corvos (ato 2).
Mesmo formato dos biomas (scripts/gerar_ambientes_elevenlabs.py): <bioma>-bed.mp3 em laço + <bioma>-e<n>.mp3 soltos,
brutos em scripts/art-src/ambiente/ → python3 scripts/build_ambientes.py normaliza para assets/audio/ambient/bioma/."""
import json, os, sys, time, urllib.request, urllib.error
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "scripts/art-src/ambiente"); MAN = os.path.join(ROOT, "assets/audio/ambient/bioma/manifest.json")
K = next((l.split("=", 1)[1].strip().strip('"') for l in open(os.path.join(ROOT, ".env")) if l.startswith("ELEVENLABS_API_KEY=")), None)
B = {
  "festa": ("Lively medieval village harvest festival outdoors, daytime: a crowd of villagers chatting and laughing in the distance, indistinct murmur with no clear words, "
            "children laughing, a cheerful folk tune on lute, flute and hand drum playing softly far away, people clapping along.",
            ["A small crowd cheering and clapping happily outdoors, no clear words", "Children laughing and running past on a dirt road",
             "Two wooden mugs clinking together in a toast with a hearty laugh", "A rooster crowing in a village", "A friendly dog barking twice in a village",
             "A quick festive hand drum roll ending with a cymbal tap"]),
  "invasao": ("Medieval village burning at night under attack: large fire roaring and crackling, wooden houses burning, distant panicked crowd screaming with no clear words, "
              "a church bell ringing in alarm far away, tense and chaotic.",
              ["A burning wooden roof beam cracking and collapsing with a crash", "A big bronze alarm bell ringing fast several times",
               "A horse neighing in panic and galloping away", "A deep war horn blowing once in the distance", "A window glass shattering from heat",
               "A fire flaring up with a loud whoosh and crackle"]),
}
def sfx(text, out, dur=None, loop=False, inf=.45):
    body = {"text": text, "model_id": "eleven_text_to_sound_v2", "loop": loop, "prompt_influence": inf}
    if dur: body["duration_seconds"] = dur
    for t in range(4):
        try:
            r = urllib.request.Request("https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_96", data=json.dumps(body).encode(), headers={"xi-api-key": K, "Content-Type": "application/json"})
            with urllib.request.urlopen(r, timeout=240) as f: open(out, "wb").write(f.read()); return True
        except urllib.error.HTTPError as e:
            msg = e.read()[:300]
            if e.code in (429, 500, 502, 503) and t < 3: time.sleep(8 * (t + 1)); continue
            raise SystemExit(f"HTTP {e.code}: {msg}")
os.makedirs(OUT, exist_ok=True)
man = json.load(open(MAN)) if os.path.exists(MAN) else {}
for b, (bed, evs) in B.items():
    f = os.path.join(OUT, f"{b}-bed.mp3"); os.path.exists(f) or (sfx(bed, f, 22, True) and print("fundo", b, flush=True))
    for i, e in enumerate(evs):
        f = os.path.join(OUT, f"{b}-e{i}.mp3"); os.path.exists(f) or (sfx(e, f, None, False, .55) and print("evento", b, i, flush=True))
    man[b] = len(evs)
json.dump(man, open(MAN, "w")); print("ok", man)
