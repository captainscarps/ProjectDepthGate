"""p216.282 — sons da transformação da Elyndra (ElevenLabs Sound Effects). Saída: assets/audio/sfx/ely-*.mp3"""
import json, os, subprocess, urllib.request
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = os.environ.get("ELEVENLABS_API_KEY") or next(l.split("=", 1)[1].strip().strip('"') for l in open(os.path.join(R, ".env")) if l.startswith("ELEVENLABS_API_KEY="))
S = {
 "ely-transform": ("Dark sorcery ritual building up: deep rumbling dark magic energy swelling and spiralling, four crystalline magic seals shattering one after another with bright chimes, a woman's voice rising into an anguished demonic wail, intense crescendo. No music.", 3.0),
 "ely-burst": ("Huge dark magical explosion with a blood-red energy blast, deep boom and debris, followed by a monstrous distorted female demon roar echoing in a stone castle hall. No music, no words.", 4.0),
}
for k, (t, d) in S.items():
    raw = os.path.join(R, "scripts/art-src/sfx-elyndra", k + ".mp3"); out = os.path.join(R, "assets/audio/sfx", k + ".mp3")
    if not os.path.exists(raw):
        body = {"text": t, "duration_seconds": d, "prompt_influence": .55, "model_id": "eleven_text_to_sound_v2"}
        rq = urllib.request.Request("https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_128", data=json.dumps(body).encode(), headers={"xi-api-key": K, "Content-Type": "application/json"})
        open(raw, "wb").write(urllib.request.urlopen(rq, timeout=120).read())
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", raw, "-af", "loudnorm=I=-12:TP=-1.5:LRA=11", "-ar", "44100", "-b:a", "128k", out], check=True)
    print(k)
