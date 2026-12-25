#!/usr/bin/env python3
"""Sons da Industrial City (p216.402) — ElevenLabs (ELEVENLABS_API_KEY). Ambiente 'industrial' em assets/audio/ambient/bioma (+ manifest) e efeitos ci-*.mp3 em assets/audio/sfx."""
import json, os, re, subprocess, sys, urllib.request
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); K = os.environ["ELEVENLABS_API_KEY"]; AMB, SFX = "assets/audio/ambient/bioma", "assets/audio/sfx"
NO = ", no music, no voices"
S = {(AMB, "industrial-bed"): ("Victorian steampunk factory city ambience at dusk: low steady rumble of distant steam engines, soft rhythmic pistons, faint gears turning, airy steam hiss, seamless ambient loop" + NO, 22, True, -27),
 (AMB, "industrial-e0"): ("A burst of steam released from a pipe valve, close, short" + NO, 2, False, -22), (AMB, "industrial-e1"): ("Distant steam locomotive whistle echoing across a city, two soft toots" + NO, 4, False, -23),
 (AMB, "industrial-e2"): ("Large clockwork gears ticking and ratcheting for a moment" + NO, 3, False, -23), (AMB, "industrial-e3"): ("Distant clock tower bell tolling once with long decay" + NO, 5, False, -24),
 (AMB, "industrial-e4"): ("Blacksmith hammer striking metal three times in a far away foundry, echo" + NO, 3, False, -24), (AMB, "industrial-e5"): ("Airship propeller passing overhead slowly, soft low hum" + NO, 5, False, -24),
 (SFX, "ci-valvula"): ("Rusty iron valve wheel turning with squeaks, then pressurized steam rushing through big pipes and a metallic clank" + NO, 3, False, -17),
 (SFX, "ci-portao"): ("Huge iron gate unlocking: heavy gears grinding, chains rattling and the gates swinging open with a deep metallic boom" + NO, 4.5, False, -16),
 (SFX, "ci-laser-carga"): ("Energy weapon charging up: furnace whine rising in pitch with crackling embers, tense" + NO, 1, False, -20),
 (SFX, "ci-laser"): ("Short fiery laser beam blast: sharp ignition crack then a searing sizzling plasma beam that cuts off" + NO, 1, False, -17),
 (SFX, "ci-sino"): ("Huge old clock tower bell struck three times slowly, inside the tower, gears starting to turn" + NO, 6, False, -16),
 (SFX, "ci-porta"): ("Old wooden door with iron hinges opening and closing, short" + NO, 1.4, False, -19),
 (SFX, "ci-golem"): ("Giant iron golem waking up: furnace igniting with a whoosh, heavy metal joints creaking, one massive metallic footstep impact, steam blast" + NO, 4, False, -15)}
for (D, n), (t, d, lp, vol) in S.items():
    f = f"{D}/{n}.mp3"
    if os.path.exists(f): continue
    b = {"text": t, "prompt_influence": .55, "duration_seconds": d, "model_id": "eleven_text_to_sound_v2"}; lp and b.update(loop=True)
    raw = urllib.request.urlopen(urllib.request.Request("https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_128", json.dumps(b).encode(), {"xi-api-key": K, "Content-Type": "application/json"}), timeout=200).read(); open("/tmp/ci.mp3", "wb").write(raw)
    m = float(re.search(r"mean_volume: (-?[\d.]+)", subprocess.run(["ffmpeg", "-i", "/tmp/ci.mp3", "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr)[1])
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "/tmp/ci.mp3", "-af", f"volume={max(-12, min(22, vol - m)):.1f}dB,alimiter=limit=0.89:level=false", "-b:a", "112k", f], check=True); print(n, os.path.getsize(f), flush=True)
p = AMB + "/manifest.json"; o = open(p).read(); j = json.loads(o); j["industrial"] = 6; open(p, "w").write(json.dumps(j, separators=(",", ":")) if '": ' not in o else json.dumps(j))
