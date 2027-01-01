#!/usr/bin/env python3
"""Sons de lugar (laços curtos que tocam na posição do objeto) e o ambiente da Babilônia. ElevenLabs sound-generation → assets/audio/ambient/lugar e /bioma.
Uso: ELEVENLABS_API_KEY=... python3 scripts/gerar_sons_lugar.py [nome…]"""
import json, os, subprocess, sys, urllib.request
import numpy as np
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); RAW = "/tmp/lugar"; A, B = "assets/audio/ambient/lugar", "assets/audio/ambient/bioma"; [os.makedirs(d, exist_ok=True) for d in (RAW, A, B)]
S = {  # nome: (texto, segundos, laço, pasta, LUFS)
 "fogo": ("Close steady crackling campfire and torch flames, warm, no music", 10, 1, A, -24), "fonte": ("Small stone fountain gently trickling water, close, no music", 10, 1, A, -25), "cascata": ("Medium waterfall pouring into a pool, constant rush, no music", 10, 1, A, -22),
 "canal": ("Calm canal water lapping softly against stone and a small wooden boat, no music", 10, 1, A, -26), "forja": ("Blacksmith hammering hot iron on an anvil in slow steady rhythm with small bellows, no voices, no music", 10, 1, A, -23), "mercado": ("Ancient middle eastern night market murmur, indistinct crowd babble without intelligible words, pottery clinks, no music", 14, 1, A, -26),
 "camelo": ("A resting camel grunts and chews softly, single animal, close, no music", 6, 0, A, -24), "cavalo": ("A calm horse snorts and shifts its hooves on cobblestone, single animal, no music", 5, 0, A, -24), "ovelha": ("One sheep bleats once then again softly, no music", 4, 0, A, -24), "galinha": ("Two hens clucking quietly while pecking, no music", 5, 0, A, -26), "cachorro": ("A sleeping dog breathes and sighs quietly, close, no music", 5, 0, A, -28), "gato": ("One short soft cat meow, no music", 2, 0, A, -26), "vaca": ("One calm cow moo, distant, no music", 4, 0, A, -26),
 "bandeira": ("Large cloth banner flapping in moderate wind, no music", 9, 1, A, -27), "corrente": ("Heavy iron chains hanging and creaking slowly, stone room, no music", 9, 1, A, -27), "lava": ("Thick lava bubbling and hissing slowly, deep rumble, no music", 10, 1, A, -23), "portal": ("Magical swirling portal hum, soft ethereal whoosh, continuous, no music", 9, 1, A, -26), "gota": ("Water drops falling in a cave with long echo, sparse, no music", 10, 1, A, -27), "cristal": ("Glowing crystal faint resonant shimmering hum, continuous, no music", 9, 1, A, -29), "moinho": ("Old wooden mill wheel turning and creaking slowly, no music", 9, 1, A, -25), "barco": ("Wooden ship hull creaking with ropes straining, gentle, no music", 10, 1, A, -26),
 "noite": ("Quiet countryside village at night, soft steady crickets, a distant owl once, very light breeze, no voices, no music", 22, 1, A, -28),
 "babilonia-bed": ("Warm desert city night ambience: soft wind over mud brick roofs, crickets, very distant people and a far lyre-like hush, no melody, no music", 20, 1, B, -27),
 "babilonia-e0": ("Distant dog barking twice in an ancient city at night", 3, 0, B, -26), "babilonia-e1": ("Clay jars clinking and being set down on stone", 3, 0, B, -26), "babilonia-e2": ("Far away oxen cart wooden wheels passing on stone road", 5, 0, B, -27), "babilonia-e3": ("Soft gust of desert wind with sand hiss", 5, 0, B, -26), "babilonia-e4": ("Small bronze temple bell struck once far away with long ring", 5, 0, B, -27), "babilonia-e5": ("An owl hoots twice at night, desert, distant", 4, 0, B, -27),
 "submundo-bed": ("Vast silent underworld hall ambience: deep airy drone, faint whispers without words, distant slow water, no melody, no music", 20, 1, B, -26),
 "submundo-e0": ("Huge ancient stone door grinding shut far away with echo", 5, 0, B, -26), "submundo-e1": ("Single deep echoing water drop in a vast cavern", 3, 0, B, -26), "submundo-e2": ("Ghostly breath passing by, no words, reverberant", 4, 0, B, -27), "submundo-e3": ("Iron chain dragged slowly far away in a stone hall", 4, 0, B, -26),
}
def faz(k):
    t, seg, laco, d, lu = S[k]; raw = f"{RAW}/{k}.mp3"
    if not os.path.exists(raw):
        r = urllib.request.Request("https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_128", json.dumps({"text": t, "duration_seconds": seg, "prompt_influence": .55}).encode(), {"xi-api-key": os.environ["ELEVENLABS_API_KEY"], "Content-Type": "application/json"}); open(raw, "wb").write(urllib.request.urlopen(r, timeout=200).read())
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", raw, "-f", "f32le", "-ac", "1", "-ar", "44100", "-"], capture_output=True, check=True).stdout, np.float32).copy()
    if laco: n = int(44100 * min(1.5, seg / 5)); x = np.linspace(0, 1, n); a = np.concatenate([a[:n] * np.sin(x * np.pi / 2) + a[-n:] * np.cos(x * np.pi / 2), a[n:-n]])
    else: f = np.minimum(1, np.minimum(np.arange(len(a)) / 400, np.arange(len(a))[::-1] / 6000)); a = a * f
    rms = np.sqrt(np.mean(a ** 2)) + 1e-9; a = np.clip(a * min(20, 10 ** (lu / 20) / rms * 1.1), -.95, .95)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "1", "-ar", "44100", "-i", "-", "-c:a", "libmp3lame", "-b:a", "80k", f"{d}/{k}.mp3"], input=a.astype(np.float32).tobytes(), check=True); return f"{k} ok"
for k in sys.argv[1:] or list(S): print(faz(k), flush=True)
m = f"{B}/manifest.json"; j = json.load(open(m)); j.update(babilonia=6, submundo=4); json.dump(j, open(m, "w"))
