#!/usr/bin/env python3
"""Sons do chefe Kraken (missão do navio) no ElevenLabs Sound Effects → assets/audio/ambient/bioma/kraken-*.mp3
(tocados pelo __nvAmb do navio). Pula o que já existe."""
import os, sys, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gerar_sfx_eleven import sfx, ROOT
OUT = os.path.join(ROOT, "assets/audio/ambient/bioma"); TMP = "/tmp/kraken-raw"
S = {
  "kraken-roar": ("A colossal sea monster roaring from the ocean, deep monstrous wet bellowing roar with gurgling water", 3.2, .6),
  "kraken-emerge": ("A gigantic creature bursting out of the stormy sea, huge water surge and heavy splashing waves", 2.6, .6),
  "kraken-burst": ("A giant slimy tentacle smashing up through the wooden deck of a ship, planks cracking and splintering", 1.6, .6),
  "kraken-slam": ("A huge heavy tentacle slamming down onto a wooden ship deck, deep wet thud with creaking wood", 1.2, .6),
  "kraken-hurt": ("A giant sea monster shrieking in pain, wet gurgling screech", 1.4, .55),
  "kraken-retract": ("A giant tentacle sliding back down through a hole into the sea, slimy wet slither and splash", 1.6, .55),
  "kraken-sink": ("A colossal sea monster sinking back into the ocean, fading groan and big bubbling water", 3.5, .55),
}
os.makedirs(TMP, exist_ok=True)
for k, (d, dur, inf) in S.items():
    f = os.path.join(OUT, k + ".mp3")
    if os.path.exists(f): continue
    raw = os.path.join(TMP, k + ".mp3"); sfx(d, raw, dur, inf)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-af", "silenceremove=start_periods=1:start_threshold=-50dB,loudnorm=I=-16:TP=-1.5", "-ac", "1", "-b:a", "96k", f], check=True)
    print("ok", k, flush=True)
