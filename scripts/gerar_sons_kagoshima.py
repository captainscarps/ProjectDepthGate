#!/usr/bin/env python3
"""Sons de Kagoshima (p216.422) — ElevenLabs (ELEVENLABS_API_KEY). Ambiente 'kagoshima' em assets/audio/ambient/bioma (+ manifest) e efeitos kg-*.mp3 em assets/audio/sfx."""
import json, os, re, subprocess, urllib.request
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); K = os.environ["ELEVENLABS_API_KEY"]; AMB, SFX = "assets/audio/ambient/bioma", "assets/audio/sfx"
NO = ", no music, no voices"
S = {(AMB, "kagoshima-bed"): ("Quiet old Japanese canal town in the late afternoon: soft breeze in willow leaves, distant crickets, a faint murmur of a small market far away, paper lanterns creaking, seamless ambient loop, no music", 22, True, -29),
 (AMB, "kagoshima-e0"): ("Small Japanese wind chime furin ringing softly in the breeze" + NO, 3, False, -25), (AMB, "kagoshima-e1"): ("Bamboo shishi-odoshi garden fountain: water trickle then one hollow bamboo knock on stone" + NO, 3, False, -23),
 (AMB, "kagoshima-e2"): ("Wooden geta sandals walking past on stone pavement, a few steps, distant" + NO, 3, False, -25), (AMB, "kagoshima-e3"): ("Crow cawing twice far away over rooftops, echo" + NO, 3, False, -25),
 (AMB, "kagoshima-e4"): ("Small wooden boat rocking and creaking against a pier with gentle water laps" + NO, 4, False, -24), (AMB, "kagoshima-e5"): ("Sudden gust of wind through willow branches and hanging paper lanterns" + NO, 4, False, -25),
 (SFX, "kg-agua"): ("Calm canal water gently lapping against stone walls, close, steady, seamless loop" + NO, 10, True, -24),
 (SFX, "kg-porta"): ("Japanese wooden sliding door shoji opening smoothly with a soft wooden knock at the end" + NO, 1.2, False, -18),
 (SFX, "kg-ancora"): ("Dark magical wind vortex bursting around a cracking stone pillar, stone shatter and whoosh" + NO, 2.6, False, -16),
 (SFX, "kg-tengu"): ("Huge crow demon arriving: massive wings beating, violent wind gust, deep menacing raven screech" + NO, 4, False, -15),
 (SFX, "kg-sino"): ("Large Japanese buddhist temple bell bonsho struck once, deep long resonance" + NO, 7, False, -17),
 (SFX, "kg-roda"): ("Old wooden water wheel starting to turn, wood creaking and water pouring from the paddles" + NO, 3.5, False, -19),
 (SFX, "kg-cha"): ("Hot tea poured from a ceramic teapot into a small cup, close" + NO, 2, False, -20)}
for (D, n), (t, d, lp, vol) in S.items():
    f = f"{D}/{n}.mp3"
    if os.path.exists(f): continue
    b = {"text": t, "prompt_influence": .55, "duration_seconds": d, "model_id": "eleven_text_to_sound_v2"}; lp and b.update(loop=True)
    raw = urllib.request.urlopen(urllib.request.Request("https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_128", json.dumps(b).encode(), {"xi-api-key": K, "Content-Type": "application/json"}), timeout=200).read(); open("/tmp/kg.mp3", "wb").write(raw)
    m = float(re.search(r"mean_volume: (-?[\d.]+)", subprocess.run(["ffmpeg", "-i", "/tmp/kg.mp3", "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr)[1])
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/kg.mp3", "-af", f"volume={max(-12, min(22, vol - m)):.1f}dB,alimiter=limit=0.89:level=false", "-b:a", "112k", f], check=True); print(n, os.path.getsize(f), flush=True)
p = AMB + "/manifest.json"; o = open(p).read(); j = json.loads(o); j["kagoshima"] = 6; open(p, "w").write(json.dumps(j, separators=(",", ":")) if '": ' not in o else json.dumps(j))
