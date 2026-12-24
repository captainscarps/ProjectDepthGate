"""Corta o silêncio do começo, nivela (mesmo volume percebido) e suaviza o fim dos sons das armas elementais → assets/audio/sfx/armas."""
import glob, os, re, subprocess
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = os.path.join(R, "assets/audio/sfx/armas"); os.makedirs(O, exist_ok=True)
ff = lambda *a: subprocess.run(["ffmpeg", "-hide_banner", "-y", *a], capture_output=True, text=True).stderr
for f in sorted(glob.glob(os.path.join(R, "scripts/art-src/elementais/sons/*.mp3"))):
    n = os.path.basename(f); w = "/tmp/_t.wav"; ff("-i", f, "-af", "volume=0dB,silenceremove=start_periods=1:start_threshold=-40dB:start_silence=0.005,areverse,silenceremove=start_periods=1:start_threshold=-46dB,areverse,highpass=f=45", "-ar", "44100", "-ac", "1", w)
    v = ff("-i", w, "-af", "volumedetect", "-f", "null", "-"); mean = float(re.search(r"mean_volume: (-?[\d.]+)", v)[1]); dur = float(re.search(r"Duration: 00:00:([\d.]+)", v)[1]); g = max(-12, min(26, (-20 if n.startswith("rastro") else -16) - mean))
    fd = min(.14, dur * .3); ff("-i", w, "-af", f"volume={g:.1f}dB,alimiter=limit=0.84:level=false,afade=t=out:st={dur - fd:.3f}:d={fd:.3f}", "-b:a", "96k", os.path.join(O, n)); print(n, round(dur, 2), round(mean, 1), "→", f"{g:+.1f} dB")
