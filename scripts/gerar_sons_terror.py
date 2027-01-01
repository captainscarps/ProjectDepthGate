#!/usr/bin/env python3
"""Sons do Cemitério e da Floresta Morta (ElevenLabs, efeitos e sussurros em inglês). Uso: ELEVENLABS_API_KEY=... python3 scripts/gerar_sons_terror.py [nome…]
Saída: scripts/art-src/sons-eleven/terror-<nome>.mp3 → assets/audio/sfx/terror-<nome>.mp3 (volume igualado)"""
import json, os, re, subprocess, sys, urllib.request
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S = R + "/scripts/art-src/sons-eleven"; O = R + "/assets/audio/sfx"; K = os.environ.get("ELEVENLABS_API_KEY", "")
F = {"grito": (2.2, .7, "sudden extremely loud terrifying female ghost scream right in your face, horror movie jump scare with violent orchestral stinger"),
 "golpe": (1.8, .7, "horror movie jump scare stinger, sharp dissonant string stab with a deep boom, no voice"),
 "golpe2": (1.6, .7, "jump scare hit, metallic screech and low impact, dry and sudden"),
 "drone": (20, .6, "dark horror ambience loop, very low drone, distant moaning wind over a graveyard at night, unsettling faint whispers, no music"),
 "sino": (5, .6, "single old cracked church bell toll far away in the fog, long decay, ominous"),
 "portao": (3, .6, "old rusty cemetery iron gate slowly creaking open"),
 "corvos": (2.5, .6, "flock of crows suddenly cawing and flapping wings taking off"),
 "riso": (3, .6, "creepy little girl giggling, echo, distant, horror"),
 "caixinha": (9, .6, "old broken music box playing a slow detuned creepy lullaby, slightly out of tune, lonely"),
 "passos": (2.6, .6, "slow heavy footsteps on wet dirt and dry leaves approaching from behind, then stop"),
 "respira": (3, .6, "close raspy monster breathing right behind your ear, horror"),
 "coracao": (1.2, .7, "single deep human heartbeat, lub dub, muffled, dry"),
 "terra": (1.6, .6, "hand bursting out of grave soil, dirt and gravel spilling, short"),
 "corda": (3, .6, "thick rope creaking under the weight of a hanging body swaying slowly"),
 "pedra": (1.4, .6, "heavy stone statue grinding and scraping on stone, short"),
 "vento": (4, .6, "sudden cold gust of wind blowing out candles, whoosh, eerie"),
 "choro": (5, .6, "woman sobbing softly far away in an empty graveyard, echo, horror"),
 "correndo": (1.6, .6, "fast running footsteps rushing through dry leaves passing by, very sudden")}
V = {"fala-atras": "Behind you.", "fala-fique": "Stay... with us.", "fala-nome": "We know your name.", "fala-olhe": "Don't turn around.", "fala-frio": "So cold... down here."}
def pede(u, d): return urllib.request.urlopen(urllib.request.Request("https://api.elevenlabs.io/v1/" + u, json.dumps(d).encode(), {"xi-api-key": K, "Content-Type": "application/json"}), timeout=180).read()
def voz():
    L = json.loads(urllib.request.urlopen(urllib.request.Request("https://api.elevenlabs.io/v1/voices", headers={"xi-api-key": K})).read())["voices"]; r = [v for v in L if re.search(r"whisper|lily|serena|charlotte|matilda", v["name"] + str(v.get("labels")), re.I)] or L; return r[0]["voice_id"], r[0]["name"]
def sai(n):
    f = f"{S}/terror-{n}.mp3"; m = float(re.search(r"mean_volume: (-?[\d.]+)", subprocess.run(["ffmpeg", "-i", f, "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr).group(1)); alvo = -15 if n in ("grito", "golpe", "golpe2") else -24 if n == "drone" else -20; g = max(-10, min(22, alvo - m))
    ex = "aecho=0.7:0.6:70|140:0.35|0.22,lowpass=f=5200," if n.startswith("fala") else ""
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f, "-af", f"{ex}volume={g:.1f}dB,alimiter=limit=0.89:level=false", "-ac", "1", "-c:a", "libmp3lame", "-b:a", "96k", f"{O}/terror-{n}.mp3"], check=True); print(n, f"{g:+.1f} dB", os.path.getsize(f"{O}/terror-{n}.mp3") // 1024, "KB")
if __name__ == "__main__":
    q = sys.argv[1:] or [*F, *V]; vz = voz() if any(n in V for n in q) else None; vz and print("voz", vz[1])
    for n in q:
        f = f"{S}/terror-{n}.mp3"
        if not os.path.exists(f):
            if n in F: d, p, t = F[n]; b = pede("sound-generation", {"text": t, "duration_seconds": d, "prompt_influence": p})
            else: b = pede(f"text-to-speech/{vz[0]}?output_format=mp3_44100_128", {"text": "[whispers] " + V[n], "model_id": "eleven_v3", "voice_settings": {"stability": .0}})
            open(f, "wb").write(b)
        sai(n)
