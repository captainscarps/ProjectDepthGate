#!/usr/bin/env python3
"""Sons e músicas do Lado Oculto da Floresta (p216.426) — ElevenLabs (ELEVENLABS_API_KEY). Ambiente 'mata' (+ manifest), camadas mt-*.mp3 e duas músicas próprias."""
import json, os, re, subprocess, urllib.request
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); K = os.environ["ELEVENLABS_API_KEY"]; AMB, SFX, MUS = "assets/audio/ambient/bioma", "assets/audio/sfx", "assets/audio/music"
NO = ", no music, no voices"
S = {(AMB, "mata-bed"): ("Deep amazon rainforest by day: layered insects, soft tropical birds far away, gentle humid breeze in big leaves, seamless ambient loop, no music", 22, True, -29),
 (AMB, "mata-e0"): ("Uirapuru amazon bird singing a short melodic flute-like song in the rainforest" + NO, 5, False, -24), (AMB, "mata-e1"): ("Pair of macaws calling while flying over a jungle, distant" + NO, 4, False, -25), (AMB, "mata-e2"): ("Howler monkeys roaring very far away in the rainforest, echo" + NO, 6, False, -28),
 (AMB, "mata-e3"): ("Leaves rustling as a small animal runs through jungle undergrowth" + NO, 3, False, -25), (AMB, "mata-e4"): ("Old jungle tree trunk creaking slowly in the wind" + NO, 4, False, -25), (AMB, "mata-e5"): ("Tree frogs calling near a stream, short" + NO, 4, False, -26),
 (SFX, "mt-cachoeira"): ("Jungle waterfall pouring into a deep pool, steady powerful water, seamless loop" + NO, 12, True, -21), (SFX, "mt-rio"): ("Small jungle river flowing between rocks, clear gentle current, seamless loop" + NO, 10, True, -25),
 (SFX, "mt-fogo"): ("Large thatch huts burning: crackling straw, wood popping, roaring flames, seamless loop" + NO, 12, True, -21), (SFX, "mt-podre"): ("Unsettling supernatural ambience in a dead silent jungle: low breathing drone, faint whispering wind, slow organic creaks, seamless loop, no music, no words", 16, True, -25), (SFX, "mt-vazio"): ("Abandoned village silence: faint wind through dry straw huts, one loose wooden chime, seamless loop" + NO, 14, True, -27),
 (SFX, "mt-maraca"): ("Indigenous maraca rattle shaken rhythmically four times with a soft spiritual shimmer at the end" + NO, 2.4, False, -18), (SFX, "mt-revela"): ("Magical forest spirits revealing a hidden path: wooden flute breath, leaves swirling, warm shimmer" + NO, 3, False, -18), (SFX, "mt-chuva"): ("Sudden tropical downpour starting with thunder and extinguishing large fires, loud hiss of steam" + NO, 6, False, -16),
 (SFX, "mt-olho"): ("Giant wet magical eye opening, deep dark pulse and distorted low tone" + NO, 2.6, False, -16), (SFX, "mt-raiz"): ("Twisted roots cracking and tearing out of the earth, wet snapping wood" + NO, 2, False, -17), (SFX, "mt-assobio"): ("Eerie sharp human whistle echoing through a dark jungle, the caipora whistle, long and haunting" + NO, 3, False, -17), (SFX, "mt-riso"): ("Wild mischievous young woman laughing maniacally in a jungle, echoing, supernatural, no words, no music", 2.6, False, -18),
 (SFX, "mt-grito"): ("Fierce young female warrior spirit roaring with rage, supernatural echo, no words, no music", 2.4, False, -15), (SFX, "mt-liberta"): ("Dark magic curse breaking apart into light, glass-like shimmer, relieved breath of the forest" + NO, 3, False, -17), (SFX, "mt-porta"): ("Pushing aside a dry palm straw curtain and stepping on beaten earth" + NO, 1.2, False, -20)}
for (D, n), (t, d, lp, vol) in S.items():
    f = f"{D}/{n}.mp3"
    if os.path.exists(f): continue
    b = {"text": t, "prompt_influence": .55, "duration_seconds": d, "model_id": "eleven_text_to_sound_v2"}; lp and b.update(loop=True)
    try: raw = urllib.request.urlopen(urllib.request.Request("https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_128", json.dumps(b).encode(), {"xi-api-key": K, "Content-Type": "application/json"}), timeout=200).read()
    except Exception as e: print(n, "ERRO", e, getattr(e, "read", lambda: b"")()[:200]); continue
    open("/tmp/mt.mp3", "wb").write(raw); m = float(re.search(r"mean_volume: (-?[\d.]+)", subprocess.run(["ffmpeg", "-i", "/tmp/mt.mp3", "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr)[1])
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/mt.mp3", "-af", f"volume={max(-12, min(22, vol - m)):.1f}dB,alimiter=limit=0.89:level=false", "-b:a", "112k", f], check=True); print(n, os.path.getsize(f), flush=True)
p = AMB + "/manifest.json"; j = json.loads(open(p).read()); j["mata"] = 6; open(p, "w").write(json.dumps(j))
M = {"musica_mata": ("Original instrumental exploration theme for a dark fantasy RPG set in the hidden side of the Amazon rainforest. Slow and contemplative: wooden indigenous flute melody, soft maracas and seed shakers, deep hand drums far apart, warm low strings, humid airy pads, mysterious and beautiful with an undertone of danger. Loopable, no ending hit. No vocals, no lyrics.", 150000),
 "musica_caipora": ("Original instrumental boss battle theme for a dark fantasy RPG: fight against a possessed Amazon forest guardian spirit. Fast tribal percussion, thundering surdo and taiko drums, aggressive maracas, fierce wooden flute riffs, distorted low strings ostinato, dark choir pads without words, a sorrowful middle section, then full intensity again. Loopable. No vocals, no lyrics.", 120000)}
for n, (t, ms) in M.items():
    f = f"{MUS}/{n}.mp3"
    if os.path.exists(f): continue
    try: raw = urllib.request.urlopen(urllib.request.Request("https://api.elevenlabs.io/v1/music?output_format=mp3_44100_128", json.dumps({"prompt": t, "music_length_ms": ms, "model_id": "music_v1"}).encode(), {"xi-api-key": K, "Content-Type": "application/json"}), timeout=900).read()
    except Exception as e: print(n, "ERRO", e, getattr(e, "read", lambda: b"")()[:300]); continue
    open("/tmp/mm.mp3", "wb").write(raw); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/mm.mp3", "-af", "loudnorm=I=-18:TP=-1.5", "-b:a", "128k", "-ar", "44100", f], check=True); print(n, os.path.getsize(f), flush=True)
