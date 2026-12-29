#!/usr/bin/env python3
"""Músicas de luta contra chefe (p216.267) — ElevenLabs Music (/v1/music), instrumentais e feitas para tocar em laço.
  boss_observador   o Observador (chefe final)
  boss_guardia      a Guardiã transformada (GUARDIAN_FALLEN, Castelo de Valdrak)
  boss_chefes       os outros chefes (no lugar de dungeon_boss / dungeon_boss_2)
  boss_chefes_dark  opção mais sombria para os outros chefes
  abertura          vídeo de abertura (logo): 10 s com começo e fim, sincronizada às cenas; não é laço
  musica_prologo    calma, do prólogo do rio até chegar ao Coração da Floresta (-13 LUFS)
Bruto em scripts/art-src/musica-chefes/<nome>.mp3 (pula o que já existe); depois o laço: os últimos 2,5 s são
misturados por cima do começo (sem emenda audível quando a música volta ao início), um corte no início e no fim para
não ter silêncio, e o volume levado a -11 LUFS (mais forte que as músicas de exploração) → assets/audio/music/<nome>.mp3.
Chave: ELEVENLABS_API_KEY.  Uso: ELEVENLABS_API_KEY=... python3 scripts/gerar_musica_chefes.py [nome…]"""
import json, os, subprocess, sys, urllib.request, urllib.error
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "scripts/art-src/musica-chefes"); os.makedirs(RAW, exist_ok=True)
OUT = os.path.join(ROOT, "assets/audio/music")
LOOP = ("Seamless loop for a video game boss battle: no intro, no build-up, no fade-in, no fade-out and no ending, "
        "full intensity from the first second to the last, so the end flows straight back into the start. "
        "Instrumental only, no lyrics, no spoken words.")
M = {
 "boss_chefes": ("Original epic dark fantasy boss battle music for an action RPG dungeon crawler, 150 BPM, D minor. Thunderous "
                 "taiko and war drums with relentless double-time percussion, aggressive staccato string ostinato, huge low "
                 "brass stabs and horn melody, distorted hybrid synth bass pulses, dark wordless male choir hits, metallic "
                 "anvil and cymbal accents. Heavy, powerful, urgent and impactful, a fight for your life. " + LOOP, 96000),
 "musica_industrial": ("Original exploration music for a steampunk industrial city in a fantasy action RPG, 92 BPM, G minor. Ticking clockwork "
                       "and pistons as gentle percussion, plucked music box and hammered dulcimer melody, warm accordion and pizzicato strings, "
                       "low cello, soft brass pads, occasional steam hiss accents and anvil taps. Mysterious, curious and slightly melancholic, "
                       "with a memorable theme, mid intensity, not a battle. Seamless loop: no intro, no fade-in, no fade-out and no ending. "
                       "Instrumental only, no lyrics, no spoken words.", 110000),
 "musica_kagoshima": ("Original exploration music for a feudal Japanese canal city at dusk under a volcano, in a fantasy action RPG, 78 BPM, in D minor using "
                      "the traditional in-sen and hirajoshi scales. Koto playing a memorable tender main theme, shakuhachi flute answering in long breaths, soft shamisen "
                      "plucks, light wooden percussion and small taiko, warm low strings underneath, occasional temple bell. Nostalgic, homecoming, "
                      "beautiful and quietly uneasy, mid-low intensity, not a battle. Seamless loop: no intro, no fade-in, no fade-out and no ending. "
                      "Instrumental only, no lyrics, no spoken words.", 110000),
 "boss_chefes_dark": ("Original very dark and menacing boss battle music for a gothic dark fantasy dungeon crawler, 132 BPM, C# minor. "
                      "Ominous low male choir chanting in Latin-like syllables, deep bowed contrabass and cello ostinato, "
                      "dissonant horror strings and string clusters, slow crushing taiko and giant timpani hits, heavy downtuned "
                      "industrial sub-bass, rusty metallic scrapes and chains, a cold tolling church bell, occasional demonic brass "
                      "swells. Gloomy, oppressive, sinister and heavy, like fighting an abomination in a cursed crypt, but still "
                      "driving and intense for combat. " + LOOP, 96000),
 "musica_prologo": ("Original very gentle and peaceful ambient music for the opening of a fantasy RPG: a traveler wakes on a boat "
                    "drifting down a misty river through an ancient enchanted forest at dawn, then walks a quiet forest trail. "
                    "70 BPM, D major / Lydian. Soft fingerpicked harp and nylon guitar, a warm wooden flute playing a slow tender "
                    "melody with long pauses, felt piano notes, airy string pads and a very low warm drone, occasional soft "
                    "chimes. Sparse, calm, hopeful and slightly mysterious, lots of space and silence between phrases so it "
                    "blends with natural forest sounds of birds, wind and water. No drums, no percussion, no choir, no vocals. "
                    "Seamless loop: no intro, no ending, no fade, same gentle mood at start and end.", 150000),
 "abertura": ("Original short cinematic opening music for the title intro of a dark fantasy action RPG called Depthgate, exactly "
              "10 seconds, perfectly timed to the picture. 0 to 2.5 s: a band of heroes walks through a dark ancient forest — a "
              "low heroic horn motif over soft war drums and a rising string ostinato. 2.5 s: a glowing runic portal opens — "
              "magical shimmer, harp glissando, celesta and choir swell. 5 s: monsters lurk in a torch-lit dungeon — the music "
              "turns dark and menacing with deep brass, taiko hits and dissonant strings, building fast. 7.5 s: the game logo "
              "appears — one massive orchestral and choir impact with a powerful final brass chord and big cymbal, then let it "
              "ring and decay to silence by 10 s. Epic, punchy, no vocals with words, no lyrics.", 10500),
 "boss_guardia": ("Original tragic and furious final-act boss battle music for a dark fantasy RPG: a holy guardian corrupted by "
                  "the seals she swore to protect. 140 BPM, C minor. A haunting wordless female soprano lament soaring over a "
                  "violent hybrid orchestra, a sacred harp and celesta motif twisted into dissonance, massive choir chants, "
                  "pounding taiko and orchestral drums, furious tremolo strings, roaring low brass and booming sub hits. Epic, "
                  "sorrowful and overwhelming at the same time. " + LOOP, 96000),
 "boss_observador": ("Original final boss battle music for a dark fantasy RPG: an ancient cosmic eldritch god, a giant eye that "
                     "watches from beyond the portals. 160 BPM, E Phrygian. Colossal cathedral pipe organ, dissonant brass "
                     "clusters, huge apocalyptic choir chanting in an invented language, relentless orchestral and taiko "
                     "percussion with blast beats, deep sub-bass drops and heartbeat thuds, eerie high violin glissandi and "
                     "whispers of reversed sounds. Terrifying, monumental, climactic: the hardest fight of the game. " + LOOP, 110000),
}
K = os.environ.get("ELEVENLABS_API_KEY")
SR, XF = 44100, 2.5

def dec(p):
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
    return np.frombuffer(b, np.float32).reshape(-1, 2).copy()

LUFS = {"musica_industrial": -15, "musica_kagoshima": -16, "musica_prologo": -13, "abertura": -12}   # prólogo: -21 → -15 (p216.271) → -13 (p216.272), por cima dos sons do rio
NOLOOP = {"abertura"}   # trilha com começo e fim (não é laço): só tira o silêncio do começo e normaliza
def enc(a, p, lufs=-11):
    tmp = p + ".wav.raw"
    a.astype(np.float32).tofile(tmp)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-i", tmp,
                    "-af", f"loudnorm=I={lufs}:TP=-1.0:LRA=9", "-ar", str(SR), "-b:a", "192k", p], check=True)
    os.remove(tmp)

def laco(src, dst):
    a = dec(src)
    # tira silêncio do começo e do fim
    e = np.abs(a).max(1); nz = np.where(e > 0.01)[0]
    if os.path.basename(dst)[:-4] in NOLOOP:
        a = a[nz[0]:]; enc(a, dst, LUFS.get(os.path.basename(dst)[:-4], -11)); return
    a = a[nz[0]:nz[-1] + 1]
    n = int(XF * SR); head, tail = a[:n], a[-n:]
    t = np.linspace(0, 1, n, dtype=np.float32)[:, None]
    mix = tail * np.cos(t * np.pi / 2) + head * np.sin(t * np.pi / 2)   # potência constante
    out = np.concatenate([mix, a[n:-n]])
    enc(out, dst, LUFS.get(os.path.basename(dst)[:-4], -11))

for k, (p, ms) in M.items():
    if sys.argv[1:] and k not in sys.argv[1:]: continue
    raw = os.path.join(RAW, k + ".mp3")
    if not os.path.exists(raw):
        if not K: sys.exit("falta ELEVENLABS_API_KEY")
        req = urllib.request.Request("https://api.elevenlabs.io/v1/music?output_format=mp3_44100_192", method="POST",
            data=json.dumps({"prompt": p, "music_length_ms": ms, "model_id": "music_v1"}).encode(),
            headers={"xi-api-key": K, "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=900) as r: open(raw, "wb").write(r.read())
        except urllib.error.HTTPError as e:
            print(k, "ERRO", e.code, e.read()[:400]); sys.exit(1)
    laco(raw, os.path.join(OUT, k + ".mp3"))
    print(k, "ok", os.path.getsize(os.path.join(OUT, k + ".mp3")), flush=True)
