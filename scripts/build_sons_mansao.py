#!/usr/bin/env python3
"""Normaliza os efeitos da Mansão (scripts/art-src/sons-eleven/mansao-*.mp3, do ElevenLabs) para assets/audio/sfx/: volume médio -18 dB, pico ≤ -1 dB."""
import os, re, subprocess
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S = os.path.join(R, "scripts/art-src/sons-eleven"); O = os.path.join(R, "assets/audio/sfx")
for fn in sorted(os.listdir(S)):
    if not fn.startswith("mansao-"): continue
    f = os.path.join(S, fn); m = float(re.search(r"mean_volume: (-?[\d.]+)", subprocess.run(["ffmpeg", "-i", f, "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr).group(1))
    g = max(-6, min(20, -18 - m)); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f, "-af", f"volume={g:.1f}dB,alimiter=limit=0.89:level=false", "-c:a", "libmp3lame", "-b:a", "96k", os.path.join(O, fn)], check=True); print(fn, f"{g:+.1f} dB")
