#!/usr/bin/env python3
"""Trilha original do DEPTHGATE (ElevenLabs Music): um tema por fase, camadas de combate, chefes, momentos e vinhetas.
Bruto em /tmp/trilha (fora do repositório); saída pronta em assets/audio/music/. Laço sem emenda e volume igualado (mesma conta de gerar_musica_chefes.py).
Uso: ELEVENLABS_API_KEY=... python3 scripts/gerar_trilha.py nome… | --lista"""
import json, os, sys, urllib.request, urllib.error
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
RAW = os.environ.get("TRILHA_BRUTO", "/tmp/trilha"); os.makedirs(RAW, exist_ok=True)
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets/audio/music")
L = " Seamless loop: no intro, no build-up, no fade-in, no fade-out and no ending, same level from the first to the last second. Instrumental only, no lyrics, no spoken words."
E = "Original exploration music for a premium dark fantasy action RPG. "
C = "Original combat music for a premium dark fantasy action RPG, mid-high intensity, clearly a fight but not a boss, steady driving rhythm. "
B = "Original boss battle music for a premium dark fantasy action RPG, very intense, memorable melodic motif, big cinematic production. "
M = {   # nome: (texto, ms, LUFS)
 # ── temas de exploração ──
 "tema_refugio": (E + "A warm safe village refuge between worlds at evening. 76 BPM, G major with modal touches. Nylon guitar and hurdy-gurdy, soft fiddle melody, wooden flute, gentle hand drum, warm cello. Cozy, hopeful, homely, a little nostalgic, a memorable tune." + L, 84000, -16),
 "tema_floresta": (E + "The Heart of the Forest, a mystical ancestral protected grove. 68 BPM, D Dorian. Soft airy flutes, delicate strings, celtic harp arpeggios, glassy pads, tiny bells, distant wordless female voice. Mysterious, ancient, magical and welcoming." + L, 90000, -17),
 "tema_deserto": (E + "A forgotten desert and a sunken temple of mirrors, Egyptian flavour. 80 BPM, E Phrygian dominant. Oud and ney flute, qanun ripples, frame drum and riq, low drones, glass-like shimmering tones like light on mirrors. Hot, vast, mysterious." + L, 84000, -16),
 "tema_catacumbas": (E + "Damp catacombs full of bones. 58 BPM, C minor. Low bowed contrabass, hollow bone and wood percussion, distant male choir hum, prepared piano, slow organ breaths, echoing single notes. Claustrophobic, dreadful, sparse." + L, 80000, -17),
 "tema_ruinas": (E + "Ancient overgrown ruins of a lost civilization, golden afternoon. 74 BPM, A Aeolian. Solo cello theme, pan flute, plucked lyre, soft timpani, stone-like mallet percussion, warm strings. Melancholic, noble, wondering." + L, 80000, -16),
 "tema_fortaleza": (E + "A volcanic fortress of dragons. 84 BPM, F minor. Low brass theme, war horns, slow heavy drums, metal chains percussion, deep male choir, growling contrabass. Oppressive, proud, dangerous." + L, 80000, -16),
 "tema_vulcao": (E + "Walking inside a volcano of ash and rivers of lava. 70 BPM, B Phrygian. Rumbling sub drones, distorted cello, deep taiko like a heartbeat, bubbling metallic textures, burning tremolo strings, low duduk melody. Suffocating heat and awe." + L, 80000, -16),
 "tema_castelo": (E + "The cursed royal castle of Valdrak, final region. 66 BPM, D minor. Pipe organ and harpsichord, tragic string theme for a fallen king, slow bells, ghostly boys choir, low timpani. Grand, gothic, tragic and majestic." + L, 88000, -16),
 "tema_cripta": (E + "A haunted forest of graves at night. 62 BPM, F sharp minor. Music box and detuned celesta, theremin-like bowed saw, muted strings, low bell, creaking wood percussion. Eerie, sorrowful, ghostly." + L, 76000, -17),
 "tema_bruxa": (E + "A witch's swamp and hut. 96 BPM, G harmonic minor, crooked waltz time. Bassoon and clarinet mischievous theme, pizzicato strings, accordion, rattles, bubbling percussion, creepy celesta. Sly, playful and wicked." + L, 72000, -16),
 "tema_navio": (E + "A pirate ship boarded by rift creatures at sea at night. 104 BPM, D minor 6/8 sea shanty feel. Fiddle, concertina, low whistle, bodhran, creaking wood and rope percussion, low strings. Adventurous, tense, salty." + L, 76000, -16),
 "tema_mare": (E + "Sunken coast and drowned temple of a deep sea horror. 60 BPM, B flat Locrian. Bowed vibraphone, whale-like glissando, waterphone, muffled choir under water, slow deep pulses, hydrophone textures. Abyssal, hypnotic, cosmic dread." + L, 80000, -17),
 "tema_mansao": (E + "An abandoned Victorian mansion with a dark secret. 64 BPM, E minor. Slightly out of tune upright piano waltz, solo violin with long vibrato, ticking clock, cold strings, distant gramophone feeling. Lonely, elegant, frightening." + L, 80000, -17),
 "tema_coliseu": (E + "A great ancient coliseum before the fights. 92 BPM, C Mixolydian. Roman brass fanfares, cornu horns, marching frame drums, low strings ostinato, crowd-like choir pads. Proud, heroic, anticipating combat." + L, 64000, -15),
 "tema_dorf": (E + "Deep dwarven caves and abandoned mines. 72 BPM, A minor. Low male humming choir, hammered anvil rhythm, hammered dulcimer melody, bass clarinet, dripping cave echoes. Sturdy, ancient, underground." + L, 72000, -16),
 "tema_fenda": (E + "A dimensional rift outside reality. 76 BPM, atonal whole-tone. Reversed bells, granular glass textures, pulsing analog synth bass, broken choir, uneasy odd-time clicks. Alien, unstable, fascinating." + L, 72000, -16),
 "tema_babilonia": (E + "Babylon at night, a lit city that time forgot, full of oil lamps. 82 BPM, in maqam Hijaz on D. Ancient lyre of Ur and oud playing a memorable tender theme, ney flute, duduk, frame drum, finger cymbals, warm low strings, faint female wordless voice. Beautiful, alive, mysterious, with a hidden sadness." + L, 100000, -16),
 # ── combate: entra por cima da exploração, que continua correndo baixinho ──
 "luta_selva": (C + "Forest and jungle fights. 132 BPM, D minor. Tribal log drums, shakers, staccato low strings, urgent flute stabs." + L, 52000, -14),
 "luta_masmorra": (C + "Dungeon and crypt fights. 128 BPM, C minor. Fast cello ostinato, deep toms, bone percussion, low choir hits." + L, 52000, -14),
 "luta_deserto": (C + "Middle eastern desert and ancient city fights. 126 BPM, D Phrygian dominant. Fast darbuka and frame drums, aggressive oud riff, low strings, zurna stabs." + L, 52000, -14),
 "luta_fogo": (C + "Fire, fortress and castle fights. 136 BPM, F minor. War drums, brass stabs, chugging low strings, anvil hits." + L, 52000, -14),
 "luta_gelo": (C + "Ice and sea fights. 130 BPM, E minor. Icy staccato violins, glassy arpeggios, heavy cold drums, low brass." + L, 52000, -14),
 "luta_oriente": (C + "Feudal Japanese city fights. 134 BPM, D in-sen scale. Taiko, aggressive shamisen riffs, shakuhachi shouts, low strings." + L, 52000, -14),
 # ── chefes ──
 "chefe_dragao": (B + "A colossal dragon. 144 BPM, F minor. Roaring low brass theme, giant drums, furious strings, epic choir." + L, 72000, -12),
 "chefe_deserto": (B + "An ancient desert guardian of mirrors. 140 BPM, E Phrygian dominant. Darbuka storm, oud and zurna motif over a hybrid orchestra, male choir." + L, 68000, -12),
 "chefe_abismo": (B + "A cosmic horror from the deep sea. 126 BPM, B flat minor. Crushing sub bass, waterphone screams, abyssal choir, slow monstrous brass." + L, 68000, -12),
 "chefe_oriente": (B + "A demon samurai lord. 146 BPM, D hirajoshi. Taiko ensemble, distorted shamisen motif, shakuhachi screams, orchestra and choir." + L, 68000, -12),
 "chefe_ammit": (B + "Ammit, the devourer of hearts, at the foot of the great scale in the underworld of Babylon. 138 BPM, D Hijaz. Huge frame drums and low war horns, lyre of Ur motif turned violent, growling contrabass, deep male choir chanting, heartbeat pulse." + L, 84000, -12),
 # ── momentos ──
 "cena_calma": ("Original very soft underscore for an important emotional dialogue in a fantasy RPG. 60 BPM, A minor to C major. Felt piano, solo cello, warm pads. Intimate, bittersweet, lots of space, no drums." + L, 64000, -20),
 "vinheta_vitoria": ("Original short triumphant victory fanfare for a dark fantasy RPG, exactly 9 seconds: immediate noble brass and strings rise, choir, one big final chord that rings out and decays to silence. Instrumental, no words.", 10000, -13),
 "vinheta_derrota": ("Original short defeat cue for a dark fantasy RPG, exactly 9 seconds: a solo cello falls over a low drum and a cold choir breath, unresolved, dying to silence. Instrumental, no words.", 10000, -15),
 # ── Dunmere, por ato ──
 "dunmere_campo": (E + "A camp of refugees in the Scottish highlands in the rain. 56 BPM, B minor. Solo fiddle lament, low whistle, quiet harp, soft drone. Sad, insecure, fragile." + L, 68000, -18),
 "dunmere_preparo": (E + "A medieval Scottish fortress prepares for a siege. 88 BPM, D Dorian. Growing bodhran and marching drums, celtic strings, bagpipe drones, anvil rhythm. Determined, tension rising but contained." + L, 72000, -16),
 "dunmere_praia": (E + "Stealth on a dark beach among enemy longships. 72 BPM, C minor. Muted low strings pulses, soft tagelharpa scrapes, distant nordic horn, tiny drum heartbeats, sea-like noise. Furtive, threatening, very quiet." + L, 64000, -19),
 "dunmere_cerco": (C + "The night siege of a Scottish castle by Viking raiders. 140 BPM, D minor. Massive war drums, celtic fiddle and bagpipes over full orchestra, nordic war horns, choir. Epic, desperate, heroic." + L, 84000, -13),
 "dunmere_vao": (B + "One man holds the gap of a gate so that everybody else can live. 120 BPM, D minor to F major. Soaring strings and solo bagpipe lament over relentless drums, choir. Emotional, intense, sacrificial." + L, 68000, -13),
 "hrafn_2": (B + "Second phase of a duel against a viking jarl with two axes. 156 BPM, C minor. Tagelharpa and throat singing motif, frantic war drums, brass, ravens-like string screams. Savage." + L, 72000, -12),
 "dunmere_final": ("Original emotional finale music for a fantasy RPG: dawn after the siege, a grandfather's sacrifice, refugees saved. 62 BPM, D major. Celtic harp, solo fiddle, low whistle, warm strings and quiet choir growing to a tender peak and coming back down." + L, 76000, -17),
 # ── Os Sete Portões ──
 "babilonia_descida": (E + "Descending seven gates into the Babylonian underworld, losing something at each one. 54 BPM, D Hijaz. Lonely lyre of Ur phrases, deep frame drum far apart, breathy ney, dark drones, whispers of choir without words. Sacred, cold, solitary." + L, 84000, -18),
 "babilonia_rainha": (E + "The weary queen of the underworld guards an empty cell for centuries. 50 BPM, D minor. Solo duduk lament, low strings, distant slow bell, faint harp. Regal, exhausted, immensely sad." + L, 64000, -18),
 "babilonia_subida": (C + "Two sisters run up out of the underworld, stronger at every gate, chased by collectors. 144 BPM, D Hijaz rising to D major. Racing frame drums, bright lyre and oud runs, brass, hopeful strings." + L, 72000, -13),
 "babilonia_amanhecer": ("Original emotional ending music for a fantasy RPG: the first dawn in ages over the city of Babylon, two sisters together. 66 BPM, D major with Hijaz colours. Lyre of Ur, ney, warm strings, soft female wordless voice, light frame drum. Tender, luminous." + L, 76000, -17),
}
def gera(k):
    p, ms, lu = M[k]; raw = f"{RAW}/{k}.mp3"
    if not os.path.exists(raw):
        r = urllib.request.Request("https://api.elevenlabs.io/v1/music?output_format=mp3_44100_192", json.dumps({"prompt": p, "music_length_ms": ms, "model_id": "music_v1"}).encode(), {"xi-api-key": os.environ["ELEVENLABS_API_KEY"], "Content-Type": "application/json"})
        try: d = urllib.request.urlopen(r, timeout=900).read()
        except urllib.error.HTTPError as e: return f"{k} ERRO {e.code} {e.read()[:300]}"
        open(raw, "wb").write(d)
    acaba(raw, f"{OUT}/{k}.mp3", lu, k.startswith("vinheta")); return f"{k} ok {os.path.getsize(f'{OUT}/{k}.mp3') // 1024} KB"
def acaba(raw, out, lu, solto):
    """laço: os últimos 2,5 s entram por cima do começo; silêncio das pontas cortado; volume em LUFS; 112 kbit/s"""
    import subprocess, numpy as np
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", raw, "-f", "f32le", "-ac", "2", "-ar", "44100", "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy(); q = np.abs(a).max(1); i = np.nonzero(q > .004)[0]; a = a[i[0]:i[-1] + 1]
    if not solto: n = int(44100 * 2.5); t = np.linspace(0, 1, n)[:, None]; c = a[:n] * np.sin(t * np.pi / 2) + a[-n:] * np.cos(t * np.pi / 2); a = np.concatenate([c, a[n:-n]])
    m = subprocess.run(["ffmpeg", "-hide_banner", "-f", "f32le", "-ac", "2", "-ar", "44100", "-i", "-", "-af", "ebur128", "-f", "null", "-"], input=a.astype(np.float32).tobytes(), capture_output=True).stderr.decode(); I = float(m.rsplit("I:", 1)[1].split("LUFS")[0]); a = a * 10 ** ((lu - I) / 20); a = np.tanh(a * .98) if np.abs(a).max() > .98 else a
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "2", "-ar", "44100", "-i", "-", "-c:a", "libmp3lame", "-b:a", "112k", "-write_xing", "1", out], input=a.astype(np.float32).tobytes(), check=True)
if __name__ == "__main__":
    if "--lista" in sys.argv: print(len(M), "faixas,", sum(v[1] for v in M.values()) / 60000, "min"); sys.exit()
    for k in sys.argv[1:] or list(M): print(gera(k), flush=True)
